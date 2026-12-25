"""The Windows side of the few things herdr-peers asks of the system directly.

Imported only on Windows; Linux and macOS never load it. Each function stands
in for one POSIX facility and keeps its guarantee, or refuses:

  open_fd        os.open with O_NOFOLLOW and a 0600 mode: a link or junction is
                 refused and a new file is readable by its owner alone
  trusted        the st_uid and mode-bit tests, from the owner and the ACL
                 (mode bits say nothing about access on Windows)
  try_lock       flock(LOCK_EX | LOCK_NB)
  run            a child in its own session, killed whole (a job object)
  process_table  ps
  StopEvent      SIGTERM: on Windows os.kill() ends a process at once, so a
                 daemon would leave its brain, key file and pid file behind

Self-contained (standard library only, no import from the helper): the plan
loop sends this file with fleet_report.py to other Windows machines.
"""
import ctypes
import msvcrt
import os
import signal
import stat
import subprocess
import threading
import time
from ctypes import wintypes

# CreateProcess and cmd.exe look for a program in the current directory first,
# and that may be a repository somebody else wrote. Children inherit this too.
os.environ['NoDefaultCurrentDirectoryInExePath'] = '1'

kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
advapi32 = ctypes.WinDLL('advapi32', use_last_error=True)
ntdll = ctypes.WinDLL('ntdll')

HANDLE, DWORD, BOOL, LPCWSTR = wintypes.HANDLE, wintypes.DWORD, wintypes.BOOL, wintypes.LPCWSTR
PTR, OUT = ctypes.c_void_p, ctypes.POINTER
INVALID_HANDLE = ctypes.c_void_p(-1).value


class SecurityAttributes(ctypes.Structure):
    _fields_ = [('length', DWORD), ('descriptor', PTR), ('inherit', BOOL)]


class ProcessEntry(ctypes.Structure):
    _fields_ = [('size', DWORD), ('usage', DWORD), ('pid', DWORD), ('heap', ctypes.c_size_t),
                ('module', DWORD), ('threads', DWORD), ('ppid', DWORD), ('priority', wintypes.LONG),
                ('flags', DWORD), ('exe', wintypes.WCHAR * 260)]


class AceHeader(ctypes.Structure):
    _fields_ = [('type', ctypes.c_ubyte), ('flags', ctypes.c_ubyte), ('size', wintypes.WORD),
                ('mask', DWORD)]


class AclHeader(ctypes.Structure):
    _fields_ = [('revision', ctypes.c_ubyte), ('pad', ctypes.c_ubyte), ('size', wintypes.WORD),
                ('count', wintypes.WORD), ('pad2', wintypes.WORD)]


def _declare(dll, name, result, *args):
    func = getattr(dll, name)
    func.restype, func.argtypes = result, args
    return func


CloseHandle = _declare(kernel32, 'CloseHandle', BOOL, HANDLE)
LocalFree = _declare(kernel32, 'LocalFree', PTR, PTR)
CreateFile = _declare(kernel32, 'CreateFileW', HANDLE, LPCWSTR, DWORD, DWORD, PTR, DWORD, DWORD, HANDLE)
GetFileType = _declare(kernel32, 'GetFileType', DWORD, HANDLE)
GetCurrentProcess = _declare(kernel32, 'GetCurrentProcess', HANDLE)
OpenProcess = _declare(kernel32, 'OpenProcess', HANDLE, DWORD, BOOL, DWORD)
GetProcessTimes = _declare(kernel32, 'GetProcessTimes', BOOL, HANDLE, PTR, PTR, PTR, PTR)
Snapshot = _declare(kernel32, 'CreateToolhelp32Snapshot', HANDLE, DWORD, DWORD)
ProcessFirst = _declare(kernel32, 'Process32FirstW', BOOL, HANDLE, OUT(ProcessEntry))
ProcessNext = _declare(kernel32, 'Process32NextW', BOOL, HANDLE, OUT(ProcessEntry))
CreateJob = _declare(kernel32, 'CreateJobObjectW', HANDLE, PTR, LPCWSTR)
AssignJob = _declare(kernel32, 'AssignProcessToJobObject', BOOL, HANDLE, HANDLE)
TerminateJob = _declare(kernel32, 'TerminateJobObject', BOOL, HANDLE, wintypes.UINT)
ResumeProcess = _declare(ntdll, 'NtResumeProcess', wintypes.LONG, HANDLE)
CreateEvent = _declare(kernel32, 'CreateEventW', HANDLE, PTR, BOOL, BOOL, LPCWSTR)
OpenEvent = _declare(kernel32, 'OpenEventW', HANDLE, DWORD, BOOL, LPCWSTR)
SetEvent = _declare(kernel32, 'SetEvent', BOOL, HANDLE)
WaitForSingleObject = _declare(kernel32, 'WaitForSingleObject', DWORD, HANDLE, DWORD)
OpenProcessToken = _declare(advapi32, 'OpenProcessToken', BOOL, HANDLE, DWORD, OUT(HANDLE))
GetTokenInformation = _declare(advapi32, 'GetTokenInformation', BOOL, HANDLE, ctypes.c_int, PTR,
                               DWORD, OUT(DWORD))
SidToString = _declare(advapi32, 'ConvertSidToStringSidW', BOOL, PTR, OUT(PTR))
SddlToDescriptor = _declare(advapi32, 'ConvertStringSecurityDescriptorToSecurityDescriptorW', BOOL,
                            LPCWSTR, DWORD, OUT(PTR), PTR)
GetSecurityInfo = _declare(advapi32, 'GetSecurityInfo', DWORD, HANDLE, ctypes.c_int, DWORD,
                           OUT(PTR), PTR, OUT(PTR), PTR, OUT(PTR))
SetFileSecurity = _declare(advapi32, 'SetFileSecurityW', BOOL, LPCWSTR, DWORD, PTR)
GetAce = _declare(advapi32, 'GetAce', BOOL, PTR, DWORD, OUT(PTR))


def _error(path=None, code=None):
    code = ctypes.get_last_error() if code is None else code
    return OSError(None, ctypes.FormatError(code).strip(), path, code)


# ------------------------------------------------------------ who can read a file

SYSTEM, ADMINS, OWNER_RIGHTS = 'S-1-5-18', 'S-1-5-32-544', 'S-1-3-4'
READ_CONTROL, SYNCHRONIZE = 0x20000, 0x100000
# Everything that changes a file, its attributes, its ACL or its owner.
WRITE_MASK = 0x2 | 0x4 | 0x10 | 0x40 | 0x100 | 0x10000 | 0x40000 | 0x80000 | 0x10000000 | 0x40000000
ALLOW_ACE = 0
DENY_ACES = (1, 6, 10, 12)
INHERIT_ONLY = 0x08
_me = None
_private_sd = {}


def _sid_text(sid):
    text = PTR()
    if not SidToString(sid, ctypes.byref(text)):
        raise _error()
    try:
        return ctypes.wstring_at(text)
    finally:
        LocalFree(text)


def my_sid():
    """This process's user, as text (`S-1-5-21-…`)."""
    global _me
    if _me is None:
        token = HANDLE()
        if not OpenProcessToken(GetCurrentProcess(), 0x8, ctypes.byref(token)):
            raise _error()
        try:
            size = DWORD()
            GetTokenInformation(token, 1, None, 0, ctypes.byref(size))
            data = ctypes.create_string_buffer(size.value)
            if not GetTokenInformation(token, 1, data, size, ctypes.byref(size)):
                raise _error()
            _me = _sid_text(ctypes.cast(data, OUT(PTR))[0])
        finally:
            CloseHandle(token)
    return _me


def _private_descriptor(directory=False):
    """A security descriptor for this user, SYSTEM and Administrators only,
    protected from what the parent directory would add. Kept for the process."""
    if directory not in _private_sd:
        flags = 'OICI' if directory else ''
        sddl = 'D:P' + ''.join('(A;%s;FA;;;%s)' % (flags, sid) for sid in (my_sid(), 'SY', 'BA'))
        found = PTR()
        if not SddlToDescriptor(sddl, 1, ctypes.byref(found), None):
            raise _error()
        _private_sd[directory] = found
    return _private_sd[directory]


def _handle_trusted(handle, others):
    owner, dacl, descriptor = PTR(), PTR(), PTR()
    if GetSecurityInfo(handle, 1, 0x1 | 0x4, ctypes.byref(owner), None, ctypes.byref(dacl), None,
                       ctypes.byref(descriptor)):
        return False
    try:
        # A file an elevated process of this user made belongs to Administrators.
        if not owner or _sid_text(owner) not in (my_sid(), ADMINS):
            return False
        if not others:
            return True
        if not dacl:
            return False   # no ACL at all: everyone has full access
        refused = WRITE_MASK if others == 0o022 else 0xFFFFFFFF
        for i in range(ctypes.cast(dacl, OUT(AclHeader))[0].count):
            ace = PTR()
            if not GetAce(dacl, i, ctypes.byref(ace)):
                return False
            head = ctypes.cast(ace, OUT(AceHeader))[0]
            if head.type in DENY_ACES or head.flags & INHERIT_ONLY:
                continue
            if head.type != ALLOW_ACE:
                return False   # an allowing entry this does not read
            if _sid_text(ace.value + ctypes.sizeof(AceHeader)) in (my_sid(), SYSTEM, ADMINS, OWNER_RIGHTS):
                continue
            if head.mask & refused:
                return False
        return True
    except OSError:
        return False
    finally:
        LocalFree(descriptor)


def trusted(fd, others=0):
    """True when the open file is this user's and nobody else has the access
    `others` names, as in a mode: 0o077 any access, 0o022 write, 0 (the owner
    alone is checked). SYSTEM and Administrators do not count, like root."""
    return _handle_trusted(msvcrt.get_osfhandle(fd), others)


def make_private(path, directory=False):
    """chmod 0600 / 0700: only this user (and SYSTEM, Administrators) from now on."""
    if not SetFileSecurity(path, 0x4 | 0x80000000, _private_descriptor(directory)):
        raise _error(path)


class PrivateDir(object):
    """A directory held open so that it cannot be renamed or replaced while a
    file in it is read (what dir_fd is for). `ok` is False unless it is a real
    directory — no link, no junction — of this user that nobody else can use."""

    def __init__(self, path):
        self.handle = CreateFile(path, 0x1 | READ_CONTROL | 0x80, 0x1 | 0x2, None, 3,
                                 0x02000000 | 0x00200000, None)
        if self.handle in (None, INVALID_HANDLE):
            raise _error(path)
        try:
            info = os.lstat(path)
            self.ok = stat.S_ISDIR(info.st_mode) and not _reparse(info) \
                and _handle_trusted(self.handle, 0o077)
        except OSError:
            self.ok = False

    def __enter__(self):
        return self

    def __exit__(self, *_exc):
        CloseHandle(self.handle)
        return False


# ------------------------------------------------------------------ files

def _reparse(info):
    return bool(getattr(info, 'st_file_attributes', 0) & 0x400)


def open_fd(path, flags, mode=0o600):
    """os.open(path, flags | O_NOFOLLOW, mode) for a regular file, in binary.
    A new file is private whatever `mode` says. Others may rename or delete it
    while it is open, as on POSIX: a log can be rotated under its writer."""
    writes = flags & (os.O_WRONLY | os.O_RDWR)
    access = 0x80 | READ_CONTROL | SYNCHRONIZE       # FILE_READ_ATTRIBUTES: fstat needs it
    if not flags & os.O_WRONLY:
        access |= 0x80000000
    if flags & os.O_APPEND:
        access |= 0x4                                # append only: atomic, also for a child
    elif writes:
        access |= 0x40000000
    if flags & os.O_CREAT:
        disposition = 1 if flags & os.O_EXCL else 4
    else:
        disposition = 3
    attributes = SecurityAttributes(ctypes.sizeof(SecurityAttributes), _private_descriptor(), False)
    handle = CreateFile(path, access, 0x1 | 0x2 | 0x4, ctypes.byref(attributes), disposition,
                        0x80 | 0x00200000, None)     # FILE_FLAG_OPEN_REPARSE_POINT
    if handle in (None, INVALID_HANDLE):
        raise _error(path)
    if GetFileType(handle) != 1:                     # a pipe, a console, NUL
        CloseHandle(handle)
        raise _error(path, 5)
    try:
        fd = msvcrt.open_osfhandle(handle, (flags & (os.O_APPEND | os.O_WRONLY | os.O_RDWR))
                                   | os.O_NOINHERIT | os.O_BINARY)
    except OSError:
        CloseHandle(handle)
        raise
    try:
        if _reparse(os.fstat(fd)):
            raise _error(path, 1920)                 # ERROR_CANT_ACCESS_FILE: a link
        if flags & os.O_TRUNC:
            os.ftruncate(fd, 0)
    except BaseException:
        os.close(fd)
        raise
    return fd


def replace(source, target, patience=2.0):
    """os.replace, trying again for a moment while a reader has `target` open."""
    deadline = time.monotonic() + patience
    while True:
        try:
            return os.replace(source, target)
        except PermissionError:
            if time.monotonic() >= deadline:
                raise
            time.sleep(0.02)


def try_lock(fd):
    """Take the exclusive lock on `fd` or raise OSError at once. Closing the
    file, or the end of the process, releases it."""
    os.lseek(fd, 0, os.SEEK_SET)
    msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)


def lock(fd):
    while True:
        try:
            return try_lock(fd)
        except OSError:
            time.sleep(0.02)


def unlock(fd):
    os.lseek(fd, 0, os.SEEK_SET)
    msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)


# --------------------------------------------------------------- processes

CREATE_SUSPENDED, NEW_GROUP = 0x4, 0x200
BREAKAWAY, NO_WINDOW = 0x01000000, 0x08000000


def run(argv, data, limit, timeout, env=None):
    """Run argv with `data` on standard input (None: no input) and read at most
    `limit` bytes of its output (0: discard it). Returns (exit status, output),
    or (None, None) when it could not start, took longer than `timeout` seconds
    or printed more; it is then killed with everything it started."""
    job = CreateJob(None, None)
    if not job:
        return None, None
    proc = reader = None
    finished = False
    try:
        try:
            proc = subprocess.Popen(list(argv), stdin=subprocess.DEVNULL if data is None else subprocess.PIPE,
                                    stdout=subprocess.PIPE if limit else subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL, env=env,
                                    creationflags=CREATE_SUSPENDED | NEW_GROUP | NO_WINDOW)
        except (OSError, ValueError):
            return None, None
        # Suspended until it is in the job: nothing it starts can be outside.
        if not AssignJob(job, int(proc._handle)) or ResumeProcess(int(proc._handle)) < 0:
            return None, None
        deadline = time.monotonic() + timeout
        chunks, state = [], {'size': 0, 'over': False}
        ended = threading.Event()

        def feed():
            try:
                proc.stdin.write(data)
            except (OSError, ValueError):
                pass
            finally:
                try:
                    proc.stdin.close()
                except (OSError, ValueError):
                    pass

        def drain():
            # Windows cannot wait on a pipe with a time limit: this thread blocks instead.
            try:
                while True:
                    chunk = os.read(proc.stdout.fileno(), 65536)
                    if not chunk:
                        break
                    state['size'] += len(chunk)
                    if state['size'] > limit:
                        state['over'] = True
                        break
                    chunks.append(chunk)
            except (OSError, ValueError):
                pass
            finally:
                ended.set()

        if data is not None:
            threading.Thread(target=feed, daemon=True).start()
        if limit:
            reader = threading.Thread(target=drain, daemon=True)
            reader.start()
            if not ended.wait(max(0.0, timeout)) or state['over']:
                return None, None
        try:
            code = proc.wait(max(0.1, deadline - time.monotonic()))
        except subprocess.TimeoutExpired:
            return None, None
        finished = True
        return code, (b''.join(chunks) if limit else None)
    finally:
        if proc is not None:
            if not finished:
                TerminateJob(job, 1)   # with a child that outlived it and still holds the pipe
                try:
                    proc.kill()        # in case it never reached the job
                except OSError:
                    pass
                proc.wait()
                if reader is not None:
                    reader.join(2)
            if proc.stdout is not None:
                proc.stdout.close()
        CloseHandle(job)


def spawn_detached(argv, fd, cwd, env):
    """Start a background process that outlives this one, its pane and its
    console; its output goes to `fd`. It has a console nobody sees, so the
    commands it runs open no window."""
    def start(extra):
        return subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=fd, stderr=fd, cwd=cwd, env=env,
                                close_fds=True, creationflags=NO_WINDOW | NEW_GROUP | extra)
    try:
        return start(BREAKAWAY)   # out of a job that ends with the pane
    except PermissionError:
        return start(0)           # that job lets nothing out


def interpreter(executable):
    """The python.exe that runs under its own pid: a virtual environment's is a
    launcher that starts another process."""
    import sys
    return getattr(sys, '_base_executable', None) or executable


def _started(pid):
    """When the process began, or None when it cannot be asked."""
    handle = OpenProcess(0x1000, False, pid)
    if not handle:
        return None
    try:
        times = [wintypes.FILETIME() for _ in range(4)]
        if not GetProcessTimes(handle, *[ctypes.byref(t) for t in times]):
            return None
        return times[0].dwHighDateTime << 32 | times[0].dwLowDateTime
    finally:
        CloseHandle(handle)


def process_table():
    """{pid: (parent pid, program)}, the program without `.exe`; {} on failure."""
    snapshot = Snapshot(0x2, 0)
    if snapshot in (None, INVALID_HANDLE):
        return {}
    table, entry = {}, ProcessEntry()
    entry.size = ctypes.sizeof(ProcessEntry)
    try:
        more = ProcessFirst(snapshot, ctypes.byref(entry))
        while more:
            table[entry.pid] = (entry.ppid, program_name(entry.exe))
            more = ProcessNext(snapshot, ctypes.byref(entry))
    finally:
        CloseHandle(snapshot)
    return table


def program_name(name):
    name = name.replace('/', '\\').rsplit('\\', 1)[-1]
    return name[:-4] if name.lower().endswith('.exe') else name


def ancestors(table, pid):
    """`pid` and its ancestors, nearest first. Windows keeps the number of a
    parent that has ended and may give it to a new process, so a `parent` that
    began after its child is not one."""
    chain, born = [], _started(pid)
    while pid in table and pid not in chain:
        chain.append(pid)
        pid = table[pid][0]
        began = _started(pid) if pid else None
        if born is not None and began is not None and began > born:
            break
        born = began
    return chain


def full_chain(table, pid, msys=''):
    """ancestors(), continued through Git Bash. When a Git Bash process runs a
    program by exec, Windows sees a parent that has ended, and the chain stops
    there. The entry script then names its own ancestors as Git Bash knows them
    (`msys`: Windows pids, nearest first); they are used only when the first is
    an ancestor of ours by Windows' own account — the script that started us."""
    chain = ancestors(table, pid)
    extra = [int(p) for p in msys.split()[:64] if p.isdigit() and len(p) < 11]
    if not extra or extra[0] not in chain:
        return chain
    for other in extra[1:]:
        for found in ancestors(table, other):
            if found not in chain:
                chain.append(found)
    return chain


# ------------------------------------------------------------- asking to stop

class StopEvent(object):
    """The daemon's side of `autopilot stop`: a named event. When somebody sets
    it, `signal.SIGINT` is raised here — the one signal that also wakes a
    sleeping main thread on Windows — and the handler does the rest."""

    def __init__(self, name):
        self.handle = CreateEvent(None, True, False, 'Global\\' + name)
        if not self.handle:
            raise _error()
        self.closing = False
        self.thread = threading.Thread(target=self._wait, daemon=True)
        self.thread.start()

    def _wait(self):
        if WaitForSingleObject(self.handle, 0xFFFFFFFF) == 0 and not self.closing:
            signal.raise_signal(signal.SIGINT)

    def close(self):
        self.closing = True
        SetEvent(self.handle)
        self.thread.join(5)
        CloseHandle(self.handle)


def ask_to_stop(name):
    """Set the event of a running daemon; OSError when it has none."""
    handle = OpenEvent(0x2, False, 'Global\\' + name)
    if not handle:
        raise _error()
    try:
        if not SetEvent(handle):
            raise _error()
    finally:
        CloseHandle(handle)
