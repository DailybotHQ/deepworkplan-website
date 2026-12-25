"""herdr-peers machine report — the plans led on this machine (stdlib only).

Self-contained on purpose: it imports nothing from the helper, needs no
Herdr pane, socket or environment, and runs on any python3 >= 3.6. The
helper imports it for `herdr-peers plans`; the autopilot daemon sends this
very file on standard input to `python3 -` on another machine, so that
machine needs no herdr-peers installed and no particular version.

It writes nothing of its own but the daemon's map, when one is handed to it,
and — only when the daemon's own pass asks for it on the daemon's machine —
the small file of repositories it has seen (`known-repos.json`). Run as
`herdr-peers plans`, or for a daemon on another machine, it writes neither.
It also lists the pending plans of the repositories it knows: plans that are
not finished and that no lead record names.
It reads the lead records and delegation logs under the state root, each
plan's `state.json`, the git top level and branch of the working
directories it is given, and — when coding-agents-kit is there — the answer
of `ak ps --json` (which account each agent runs on, and its cached usage).
That one command is the kit's, not a plain read: as it lists the sessions it
prunes its own records of sessions that have ended. Run for a daemon on
another machine (`python3 -`), the report names no profile: an account's
`profile` is null there, so profile names stay on the machine that holds them.
Everything it reads is data: parsed with strict
checks, never executed, and a file it cannot trust is reported as
`unreadable`, never guessed. When the state root itself cannot be read the
report says `unknown` — never an empty list, which would mean "no plans".
"""
import base64
import calendar
import hashlib
import json
import ntpath
import os
import posixpath
import re
import select
import shutil
import signal
import stat
import subprocess
import sys
import time
import unicodedata

SCHEMA = 'herdr-peers/plans-v1'
QUEUE_SCHEMA = 'dwp-queue-v1'
MAX_QUEUE_BYTES = 64 * 1024
MAX_QUEUE_ITEMS = 64
MAX_JOURNAL_BYTES = 8 * 1024 * 1024
MAX_CONTRACT_BYTES = 1024 * 1024
MAX_CONTRACTS = 64
QUEUE_STATES = ('queued', 'started', 'done', 'skipped')
QUEUE_STARTS = ('prompt-lead', 'launch')
FLEET_SCHEMA = 'herdr-peers/fleet-v1'
FLEET_FILE = 'fleet.json'
MAX_FLEET_BYTES = 2 * 1024 * 1024
REPORT_VERSION = 1
LEAD_SCHEMA = 'herdr-peers/lead-v1'
MAX_LEAD_BYTES = 64 * 1024
MAX_STATE_BYTES = 4 * 1024 * 1024
MAX_LOG_BYTES = 64 * 1024 * 1024
MAX_PLANS = 256
MAX_PANES = 512
MAX_LIST = 32
MAX_EPOCH = 10 ** 9
GIT_TIMEOUT = 5
# Every git call the report makes on a repository it was only told about: no
# fsmonitor hook of that repository is run, and no optional lock is taken.
GIT_BASE = ('git', '-c', 'core.fsmonitor=false')
OPEN_ASK_WINDOW = 2 * 3600   # an ask older than this was abandoned, not awaited
SESSIONS_SCHEMA = 'sessions-v1'   # coding-agents-kit's `ak ps --json` (provisional until the kit ships it)
AK_PS_ARGV = ('ps', '--json')     # the one command asked of `ak`, after its path: fixed
AK_TIMEOUT = 10                   # seconds `ak ps --json` may take
MAX_AK_BYTES = 256 * 1024         # a longer answer is refused whole
MAX_SESSIONS = 512
MAX_AGE_S = 10 ** 9
# Pending plans: not finished, named by no lead record, in a known repository.
PENDING_WINDOW = 14 * 86400        # a plan unchanged for longer is abandoned, not pending
KNOWN_REPO_WINDOW = 30 * 86400     # a repository whose agents closed is still known this long
MAX_KNOWN_REPOS = 128
MAX_KNOWN_BYTES = 256 * 1024
KNOWN_REPOS_FILE = 'known-repos.json'
KNOWN_REPOS_SCHEMA = 'herdr-peers/known-repos-v1'
MAX_PENDING_ENTRIES = 256          # entries of one repository's plans directory looked at
MAX_PENDING = 64                   # pending plans in one report
MAX_TRACKED_BYTES = 256 * 1024     # a longer `git ls-files` answer counts every plan as tracked
PENDING_KEYS = frozenset(('plan', 'repo_root', 'plan_dir', 'class', 'blocker_class', 'progress',
                          'state_updated_at', 'tasks_done', 'tasks_total', 'current_task',
                          'approved', 'began', 'tracked', 'panes', 'detail'))

MACHINE_RE = r'(?:local|[A-Za-z0-9][A-Za-z0-9._-]{0,63})'
PANE_RE = r'[A-Za-z0-9]{1,32}:[A-Za-z0-9]{1,32}'
ADDR_RE = re.compile(r'^(%s):(%s)\Z' % (MACHINE_RE, PANE_RE))  # \Z: no trailing newline
PLAN_RE = re.compile(r'(?=.{1,128}$)[A-Za-z0-9][A-Za-z0-9._-]*(?:/[A-Za-z0-9][A-Za-z0-9._-]*)*')
TS_RE = re.compile(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z')
SERVER_DIR_RE = re.compile(r'[0-9a-f]{64}')
BRANCH_RE = re.compile(r'[A-Za-z0-9][A-Za-z0-9._/@+-]{0,199}')
BLOCK_CLASS_RE = re.compile(r'\bC[1-7]\b')
CLASS_RE = re.compile(r'C[1-7]')
APPOINT_GRANTS = ('lanes', 'lanes:any-kind')
TASK_STATUSES = ('pending', 'in_progress', 'completed', 'blocked', 'skipped')
TITLE_MAX = 120
SUMMARY_LINES = 14        # lines of the plan's PROGRESS.md shown as its summary
SUMMARY_LINE_MAX = 200
MAX_DETAIL_TASKS = 64
MAX_SIDE_BYTES = 256 * 1024  # PROGRESS.md, contract.json, manifest.json
STATUS_KEYS = ('pending', 'in_progress', 'completed', 'blocked', 'skipped')
TASK_ID_RE = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,63}')
NOFOLLOW = getattr(os, 'O_NOFOLLOW', 0)
ACCOUNT_KIND_RE = re.compile(r'[a-z][a-z0-9-]{0,31}')   # an agent kind or a provider
PROFILE_RE = re.compile(r'@[A-Za-z0-9._-]{1,64}')
ACCOUNT_TS_RE = re.compile(r'(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})(?:\.\d{1,9})?(?:Z|\+00:00)')
POSTURES = ('ask', 'auto')
VERDICTS = ('ok', 'low', 'critical', 'unknown')
ACCOUNT_KEYS = ('kind', 'profile', 'provider', 'posture', 'verdict', 'headroom_pct', 'resets_at',
                'age_s', 'cli', 'pid_verified')


WINPORT_B64 = None  # replaced by the daemon when it sends this file to a Windows machine


def _load_winport():
    """winport.py, the Windows side of this module: sent along by the daemon, or
    next to this file. None on every other system."""
    if os.name != 'nt':
        return None
    if WINPORT_B64:
        import types
        module = types.ModuleType('winport')
        exec(compile(base64.b64decode(WINPORT_B64).decode('utf-8'), 'winport.py', 'exec'), module.__dict__)
        return module
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import winport as module
    return module


winport = _load_winport()


def open_fd(path, flags, mode=0o600):
    """os.open without following a symlink; on Windows a new file is private by its ACL."""
    if winport:
        return winport.open_fd(path, flags, mode)
    return os.open(path, flags | NOFOLLOW, mode)


def trusted_fd(fd, info, others):
    """True when the open file is this user's and grants nobody else the access
    in the mode bits `others` (on Windows: by its owner and its ACL)."""
    if winport:
        return winport.trusted(fd, others)
    return info.st_uid == os.getuid() and not info.st_mode & others


def replace_file(source, target):
    (winport.replace if winport else os.replace)(source, target)


def state_root():
    root = os.environ.get('XDG_STATE_HOME')
    if not root:
        root = os.path.join(os.path.expanduser('~'), '.local', 'state')
    return os.path.join(root, 'herdr-peers')


DRIVE_RE = re.compile(r'[A-Za-z]:[\\/]')


def map_path(value):
    """An absolute path of any machine — `/…` or `C:\\…` — free of control
    characters, or None. For what a report or the map says about a machine
    that may run another system; never for a path to open here (clean_path)."""
    if not isinstance(value, str) or not value or len(value) > 4096 \
            or not (value.startswith('/') or DRIVE_RE.match(value)):
        return None
    if any(ord(c) < 32 or ord(c) == 127 for c in value):
        return None
    return value


def clean_path(value):
    """map_path() of this machine's own system, or None. On Windows a drive
    path only: opening `//host/share` would send this user's login to `host`."""
    if map_path(value) is None or bool(DRIVE_RE.match(value)) != (os.name == 'nt'):
        return None
    return value


def path_join(base, *parts):
    """os.path.join in the form `base` has, whatever this machine runs."""
    return (ntpath if DRIVE_RE.match(base) else posixpath).join(base, *parts)


def path_name(path):
    """The last component of a path of any machine."""
    return ntpath.basename(path.rstrip('\\/')) if DRIVE_RE.match(path) else os.path.basename(path.rstrip('/'))


def read_small(path, limit):
    """The bytes of a regular file opened without following a symlink, or
    None when it is missing, not regular, a symlink or larger than `limit`."""
    try:
        fd = open_fd(path, os.O_RDONLY)
    except OSError:
        return None
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_size > limit:
            return None
        chunks, left = [], limit + 1
        while left > 0:
            chunk = os.read(fd, min(left, 1 << 16))
            if not chunk:
                break
            chunks.append(chunk)
            left -= len(chunk)
        data = b''.join(chunks)
        return data if len(data) <= limit else None
    except OSError:
        return None
    finally:
        os.close(fd)


def load_json(path, limit):
    data = read_small(path, limit)
    if data is None:
        return None
    try:
        return json.loads(data.decode('utf-8'))
    except (ValueError, UnicodeDecodeError, RecursionError):
        return None


def valid_addresses(items):
    return (isinstance(items, list) and len(items) <= MAX_LIST
            and all(isinstance(a, str) and ADDR_RE.match(a) for a in items))


def lead_record(data):
    """The lead-v1 record inside a stored lead file, or None when it is not
    one. Strict: the file is data until it proves well formed."""
    if not isinstance(data, dict) or not isinstance(data.get('record'), dict):
        return None
    rec = dict(data['record'])
    if 'repo_root' in data:
        rec['repo_root'] = data['repo_root']
    # lead-v2's grant lives in the envelope (the stored record stays lead-v1).
    grant = data.get('appoint')
    rec['appoint'] = grant if grant in APPOINT_GRANTS else None
    rec['appointed'] = data.get('record_via') == 'appointment'  # this epoch came by appointment
    rec['revived'] = data.get('record_via') == 'revive'        # this epoch came by revive (2.2.0)
    # The plan's revive budget, kept in the envelope (2.2.0): survives a daemon restart.
    rec['revives'] = data.get('revives') if isinstance(data.get('revives'), int) \
        and not isinstance(data.get('revives'), bool) and 0 <= data['revives'] <= 1000 else 0
    rec['revived_at'] = data.get('revived_at') if isinstance(data.get('revived_at'), str) \
        and TS_RE.fullmatch(data['revived_at']) else None
    if rec.get('schema') != LEAD_SCHEMA:
        return None
    if not isinstance(rec.get('plan'), str) or not PLAN_RE.fullmatch(rec['plan']):
        return None
    lead = rec.get('lead')
    if lead is not None and not (isinstance(lead, str) and ADDR_RE.match(lead)):
        return None
    epoch = rec.get('epoch')
    if not isinstance(epoch, int) or isinstance(epoch, bool) or not 1 <= epoch <= MAX_EPOCH:
        return None
    if not valid_addresses(rec.get('succession')) or not valid_addresses(rec.get('lanes')):
        return None
    if not isinstance(rec.get('updated_at'), str) or not TS_RE.fullmatch(rec['updated_at']):
        return None
    root = rec.get('repo_root')
    rec['repo_root'] = clean_path(root) if root is not None else None
    return rec


def default_server_dir():
    """The state directory name of the Herdr server at the default socket
    path. Outside a pane there is no socket in the environment, so this is
    how the report tells the current server's records from those an older
    server left behind."""
    config = os.environ.get('XDG_CONFIG_HOME') or (os.environ.get('APPDATA') if os.name == 'nt' else None) \
        or os.path.join(os.path.expanduser('~'), '.config')
    socket_path = os.environ.get('HERDR_SOCKET_PATH') or os.path.join(config, 'herdr', 'herdr.sock')
    server_id = 'sha256:' + hashlib.sha256(('socket:' + socket_path).encode('utf-8')).hexdigest()
    return hashlib.sha256(server_id.encode('utf-8')).hexdigest()


def server_dirs(root, servers=None):
    """The server directories to read: those named by the caller (the helper
    knows its own); else the default socket's, when it exists; else every
    one — a machine with a single server keeps its records in one anyway."""
    names = [n for n in sorted(os.listdir(root)) if SERVER_DIR_RE.fullmatch(n)]
    if servers is not None:
        return [n for n in names if n in servers]
    default = default_server_dir()
    return [default] if default in names else names


def lead_records(root, servers=None):
    """Every valid lead record of the chosen server directories, as (server
    dir, record). Raises OSError when the root exists and cannot be listed."""
    out = []
    if not os.path.isdir(root):
        return out
    for server in server_dirs(root, servers):
        leads = os.path.join(root, server, 'leads')
        try:
            names = sorted(os.listdir(leads))
        except OSError:
            continue
        for name in names:
            if not name.endswith('.json'):
                continue
            rec = lead_record(load_json(os.path.join(leads, name), MAX_LEAD_BYTES))
            if rec is not None:
                out.append((server, rec))
    return out


def newest_per_plan(found):
    """One record per plan id: the highest epoch, then the latest update."""
    best = {}
    for server, rec in found:
        key = rec['plan']
        cur = best.get(key)
        if cur is None or (rec['epoch'], rec['updated_at']) > (cur[1]['epoch'], cur[1]['updated_at']):
            best[key] = (server, rec)
    return [best[k] for k in sorted(best)][:MAX_PLANS]


# Token shapes (the helper's own list, kept here because this module is
# self-contained): free text on the map never carries one.
TOKEN_PATTERNS = [
    re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    re.compile(r'\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b'),
    re.compile(r'\bgithub_pat_[A-Za-z0-9_]{40,}\b'),
    re.compile(r'\bsk-ant-[A-Za-z0-9_-]{20,}'),
    re.compile(r'\bsk-(proj-)?[A-Za-z0-9]{32,}\b'),
    re.compile(r'\bxox[abposr]-[A-Za-z0-9-]{10,}'),
    re.compile(r'\bAKIA[0-9A-Z]{16}\b'),
]
SECRET_NAME_RE = re.compile(r'(_API_KEY|_TOKEN|_SECRET|_SECRET_KEY|_ACCESS_KEY|_PASSWORD)$', re.I)
REDACTED = '[redacted]'
UNSAFE_CATEGORIES = ('Cc', 'Cf', 'Zl', 'Zp', 'Co', 'Cs')


def redact(text):
    """`text` with token shapes and the values of this machine's secret-named
    environment variables replaced by [redacted]."""
    for pattern in TOKEN_PATTERNS:
        text = pattern.sub(REDACTED, text)
    for name, value in os.environ.items():
        if SECRET_NAME_RE.search(name) and len(value) >= 8 and value in text:
            text = text.replace(value, REDACTED)
    return text


def clean_text(value, limit=TITLE_MAX):
    """A short single-line text safe to show and to copy: control, format
    (bidi, soft hyphen, tag), separator and private-use characters become
    spaces, token shapes are redacted, runs of spaces collapse, the result is
    cut to `limit`."""
    if not isinstance(value, str):
        return None
    text = ''.join(' ' if unicodedata.category(ch) in UNSAFE_CATEGORIES else ch
                   for ch in value[:limit * 4])
    text = ' '.join(redact(text).split())
    # No space left at the cut: valid_line() takes only text this returns unchanged,
    # and one refused title refuses the whole machine's report.
    return text[:limit].rstrip() or None


def task_progress(state):
    """(done, total, current task) of a parsed state with a valid task list:
    the current task is the first in progress, else the first pending, as
    {'id', 'title'}; None when every task is settled."""
    tasks = state.get('tasks') if isinstance(state, dict) else None
    if not isinstance(tasks, list) or not tasks:
        return None, None, None
    done = sum(1 for t in tasks if isinstance(t, dict) and t.get('status') in ('completed', 'skipped'))
    current = None
    for wanted in ('in_progress', 'blocked', 'pending'):
        for task in tasks:
            if isinstance(task, dict) and task.get('status') == wanted:
                ident = str(task.get('id'))
                current = {'id': ident if TASK_ID_RE.fullmatch(ident) else None,
                           'title': clean_text(task.get('title') or task.get('file'))}
                break
        if current:
            break
    return done, len(tasks), current


def plan_title(plan_dir):
    """The plan's title from its contract (v6/v7) or manifest, else None."""
    for name in ('contract.json', 'manifest.json'):
        data = load_json(os.path.join(plan_dir, name), MAX_SIDE_BYTES)
        if isinstance(data, dict) and isinstance(data.get('title'), str):
            return clean_text(data['title'])
    return None


def plan_summary(plan_dir):
    """(lines, written at) of the plan's own PROGRESS.md — the working index
    its agents keep: goal, active task, next action, blockers. Shown as the
    plan's summary, as text; None when there is none."""
    path = os.path.join(plan_dir, 'PROGRESS.md')
    data = read_small(path, MAX_SIDE_BYTES)
    if data is None:
        return None, None
    lines = []
    fenced = False
    for raw in data.decode('utf-8', 'replace').splitlines():
        text = raw.strip()
        if text.startswith('```') or text.startswith('~~~'):
            fenced = not fenced
            continue
        if fenced or not text or set(text) <= set('-=|:#* ') \
                or (text.startswith('# ') and not lines):
            continue  # blank, a rule, a fence, or the file's own title
        text = text.lstrip('#').strip()
        text = clean_text(text, SUMMARY_LINE_MAX)
        if text:
            lines.append(text)
        if len(lines) >= SUMMARY_LINES:
            break
    try:
        stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(os.stat(path).st_mtime))
    except OSError:
        stamp = None
    return lines or None, stamp


def plan_detail(state, plan_dir):
    """What a reader needs to follow one plan without asking its agents: its
    title, every task with its status, the blocker as recorded, and the
    summary its agents keep in PROGRESS.md. Text only, cleaned and bounded."""
    every = [t for t in (state.get('tasks') or []) if isinstance(t, dict)]
    start = 0
    if len(every) > MAX_DETAIL_TASKS:
        # A long plan: show a window that keeps the current task in view.
        live = [i for i, t in enumerate(every) if t.get('status') in ('in_progress', 'blocked', 'pending')]
        at = live[0] if live else len(every) - 1
        start = max(0, min(at - 16, len(every) - MAX_DETAIL_TASKS))
    tasks = []
    for task in every[start:start + MAX_DETAIL_TASKS]:
        if not isinstance(task, dict):
            continue
        ident = str(task.get('id'))
        tasks.append({'id': ident if TASK_ID_RE.fullmatch(ident) else None,
                      'title': clean_text(task.get('title') or task.get('file')),
                      'status': task.get('status') if task.get('status') in STATUS_KEYS else None})
    blocker = state.get('blocked') if 'blocked' in state else state.get('blocker')
    block = None
    if isinstance(blocker, dict):
        block = {'reason': clean_text(blocker.get('reason') if isinstance(blocker.get('reason'), str)
                                      else None, SUMMARY_LINE_MAX),
                 'needs': clean_text(blocker.get('needs') if isinstance(blocker.get('needs'), str)
                                     else None, SUMMARY_LINE_MAX),
                 # Who the plan says may resolve it: a field the plan writes, never prose.
                 # A blocker whose explicit class is not one of C1-C7 backs no resolver.
                 'resolver': blocker.get('resolver') if blocker.get('resolver') in ('lead', 'human')
                 and (blocker.get('class') is None
                      or (isinstance(blocker.get('class'), str) and CLASS_RE.fullmatch(blocker['class'])))
                 else None}
    summary, written = plan_summary(plan_dir)
    return {'title': plan_title(plan_dir), 'tasks': tasks, 'tasks_from': start, 'blocker': block,
            'summary': summary, 'summary_at': written}


UNREADABLE_REASONS = ('missing', 'parse', 'shape')   # no state.json; it does not parse; an unknown shape


def classify(state):
    """(class, blocker class, progress digest) of a parsed state.json.

    Two shapes are accepted: the v5 state (top-level `status`, `blocked`,
    `checkpoint`, `completed_count`) and the v6/v7 snapshot (`tasks[].status`,
    `blocker`). Anything else is unreadable: a status is never guessed."""
    if not isinstance(state, dict):
        return 'unreadable', None, None
    tasks = state.get('tasks')
    if tasks is None and state.get('status') in TASK_STATUSES:
        tasks = []  # a state that keeps only its top-level status
    if not isinstance(tasks, list) or (not tasks and state.get('status') not in TASK_STATUSES) \
            or len(tasks) > 4096:
        return 'unreadable', None, None
    statuses, satisfied = [], 0
    for task in tasks:
        if not isinstance(task, dict) or task.get('status') not in TASK_STATUSES:
            return 'unreadable', None, None
        statuses.append(task['status'])
        criteria = task.get('criteria')
        if isinstance(criteria, list):
            satisfied += sum(1 for c in criteria if isinstance(c, dict) and c.get('satisfied') is True)
    top = state.get('status')
    if top is not None and top not in TASK_STATUSES:
        return 'unreadable', None, None
    blocker = state.get('blocked') if 'blocked' in state else state.get('blocker')
    if blocker is not None and not isinstance(blocker, dict):
        return 'unreadable', None, None
    done = bool(statuses) and all(s in ('completed', 'skipped') for s in statuses) \
        and 'completed' in statuses
    if top == 'completed' or (top is None and done):
        cls = 'completed'
    elif blocker or top == 'blocked' or 'blocked' in statuses:
        cls = 'blocked'
    else:
        cls = 'open'
    block_class = None
    if cls == 'blocked' and blocker:
        named = blocker.get('class')
        if isinstance(named, str) and CLASS_RE.fullmatch(named):
            block_class = named   # an explicit class (plan-snapshot/v8 always records one) wins over prose
        elif named is None:
            text = ' '.join(str(blocker.get(k) or '') for k in ('needs', 'reason'))[:2000]
            found = BLOCK_CLASS_RE.search(text)
            block_class = found.group(0) if found else None
    progress = hashlib.sha256(json.dumps(
        [top, statuses, satisfied, state.get('checkpoint'), blocker, state.get('completed_count')],
        sort_keys=True, default=str).encode('utf-8')).hexdigest()[:16]
    return cls, block_class, progress


def plan_state_path(base, plan_id):
    """The plan's state.json under <base> (the `.dwp`, `plans`, <id> path
    components) when it stays inside <base>, else None."""
    if not base:
        return None
    path = os.path.join(base, '.dwp', 'plans', plan_id, 'state.json')
    try:
        real_base = os.path.realpath(base)
        real = os.path.realpath(path)
    except OSError:
        return None
    if real != os.path.join(real_base, '.dwp', 'plans', plan_id, 'state.json'):
        return None  # a symlink somewhere on the way leaves the repository
    return path if os.path.isfile(path) else None


def native_path(path):
    """A path git printed, in this system's own form (on Windows git writes `C:/…`)."""
    return os.path.realpath(path) if winport and clean_path(path) else path


class Git(object):
    """Top level and branch of a directory, asked once per directory."""

    def __init__(self):
        self.seen = {}
        self.common = {}

    def common_dir(self, path):
        """The repository's common git directory for `path` (the same for a
        checkout and all its linked worktrees), or None."""
        path = clean_path(path)
        if path is None:
            return None
        if path not in self.common:
            found = None
            if os.path.isdir(path):
                try:
                    proc = subprocess.run(list(GIT_BASE) + ['-C', path, 'rev-parse', '--git-common-dir'],
                                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                          stdin=subprocess.DEVNULL, timeout=GIT_TIMEOUT,
                                          env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'))
                    out = proc.stdout.decode('utf-8', 'replace').strip()
                    if proc.returncode == 0 and out:
                        found = os.path.realpath(os.path.join(path, out))
                except (OSError, subprocess.SubprocessError):
                    pass
            self.common[path] = found
        return self.common[path]

    def lookup(self, cwd):
        cwd = clean_path(cwd)
        if cwd is None:
            return None, None
        if cwd in self.seen:
            return self.seen[cwd]
        top = branch = None
        if os.path.isdir(cwd):
            try:
                proc = subprocess.run(
                    list(GIT_BASE) + ['-C', cwd, 'rev-parse', '--show-toplevel', '--abbrev-ref', 'HEAD'],
                    stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL,
                    timeout=GIT_TIMEOUT, env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'))
                lines = proc.stdout.decode('utf-8', 'replace').splitlines()
                if proc.returncode == 0 and lines:
                    top = clean_path(native_path(lines[0]))
                    if len(lines) > 1 and BRANCH_RE.fullmatch(lines[1]):
                        branch = lines[1]
                elif lines:
                    # A repository with no commit yet: the top level is still known.
                    top = clean_path(native_path(lines[0]))
            except (OSError, subprocess.SubprocessError):
                pass
        self.seen[cwd] = (top, branch)
        return top, branch


def recent(stamp, cutoff):
    """True when an ISO-8601 UTC stamp is at or after `cutoff` (same format:
    the strings order like the times); a stamp that is not one counts as
    recent, so an unparseable ask is still awaited."""
    if not isinstance(stamp, str) or not TS_RE.fullmatch(stamp):
        return True
    return stamp[:19] >= cutoff


def caller_records(path):
    """{ask id: (state, self, ts)} of the latest caller record per ask in a log file (opened without following a symlink,
    at most MAX_LOG_BYTES), streamed so memory stays flat whatever its size;
    None when it cannot be read."""
    try:
        fd = open_fd(path, os.O_RDONLY)
    except OSError:
        return None
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_LOG_BYTES:
            os.close(fd)
            return None
        handle = os.fdopen(fd, 'rb')
    except OSError:
        os.close(fd)
        return None
    latest = {}
    with handle:
        try:
            for line in handle:
                if b'"caller"' not in line:
                    continue  # most lines are other roles: skip them before parsing
                try:
                    rec = json.loads(line.decode('utf-8'))
                except (ValueError, UnicodeDecodeError):
                    continue
                if isinstance(rec, dict) and rec.get('role') == 'caller' \
                        and isinstance(rec.get('id'), str):
                    # Only what the count needs is kept: memory stays flat.
                    latest[rec['id']] = (rec.get('state'), rec.get('self'), rec.get('ts'))
        except OSError:
            return None
    return latest


def launched_asks(root, server, cache):
    """The asks still `launched` in one server's delegation log, as (state,
    self, ts), parsed once per report (`cache`); [] without a log; None when
    it cannot be read."""
    if server in cache:
        return cache[server]
    path = os.path.join(root, server, 'log.ndjson')
    if not os.path.exists(path):
        cache[server] = []
        return cache[server]
    latest = caller_records(path)
    if latest is None:
        cache[server] = None
        return None
    cache[server] = [v for v in latest.values() if v[0] == 'launched']
    return cache[server]


def open_asks(root, server, pane, now=None, cache=None):
    """How many asks this pane still awaits, from the delegation log of its
    server directory; None when the log cannot be counted. An ask launched
    more than OPEN_ASK_WINDOW ago is not awaited any more."""
    now = time.time() if now is None else now
    latest = launched_asks(root, server, {} if cache is None else cache)
    if latest is None:
        return None
    cutoff = time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(now - OPEN_ASK_WINDOW))
    count = 0
    for _state, self_addr, stamp in latest:
        match = ADDR_RE.match(self_addr or '') if isinstance(self_addr, str) else None
        if match and match.group(2) == pane and recent(stamp, cutoff):
            count += 1
    return count


def describe_plan(root, server, rec, panes, git, now=None, logs=None):
    plan_id = rec['plan'].rsplit('/', 1)[-1]
    lead = rec['lead']
    lead_pane = ADDR_RE.match(lead).group(2) if lead else None
    lead_local = bool(lead) and ADDR_RE.match(lead).group(1) == 'local'
    bases = []
    lead_top = None
    if lead_local and lead_pane in panes:
        lead_top, _branch = git.lookup(panes[lead_pane])
        if lead_top:
            bases.append(lead_top)
    if rec.get('repo_root') and rec['repo_root'] not in bases:
        bases.append(rec['repo_root'])
    path = found_at = None
    for base in bases:
        path = plan_state_path(base, plan_id)
        if path:
            found_at = base
            break
    # Does the pane the record names still work in the plan's repository? A
    # reused pane id (after a Herdr restart) would not. None when unknown.
    lead_in_repo = None
    if lead_top and (rec.get('repo_root') or found_at):
        # Known only when the pane's directory is in a git repository here. The
        # same repository is the same common git directory, so a lead in a
        # linked worktree still counts; another repository means the pane does
        # something else now.
        mine = git.common_dir(panes[lead_pane])
        theirs = git.common_dir(found_at or rec.get('repo_root'))
        if mine and theirs:
            lead_in_repo = mine == theirs
        else:
            lead_in_repo = lead_top == found_at or lead_top == rec.get('repo_root')
    cls, block_class, progress, updated = 'unreadable', None, None, None
    done = total = current = detail = None
    why = 'missing'  # why a plan is unreadable: no state.json, it does not parse, or an unknown shape
    if path:
        state = load_json(path, MAX_STATE_BYTES)
        cls, block_class, progress = classify(state)
        why = 'parse' if state is None else 'shape'
        if cls != 'unreadable':
            done, total, current = task_progress(state)
        if cls in ('open', 'blocked'):  # a finished plan needs no detail on the map
            detail = plan_detail(state, os.path.dirname(path))
        if isinstance(state, dict) and isinstance(state.get('updated_at'), str) \
                and TS_RE.fullmatch(state['updated_at']):
            updated = state['updated_at']
    return {
        'plan': rec['plan'], 'server': server, 'lead': lead, 'epoch': rec['epoch'],
        'succession': rec['succession'], 'lanes': rec['lanes'], 'repo_root': rec.get('repo_root'),
        'plan_dir': os.path.dirname(path) if path else None, 'class': cls,
        'blocker_class': block_class, 'progress': progress, 'state_updated_at': updated,
        'unreadable_reason': why if cls == 'unreadable' else None,
        'updated_at': rec['updated_at'], 'lead_in_repo': lead_in_repo,
        'tasks_done': done, 'tasks_total': total, 'current_task': current, 'detail': detail,
        'appoint': rec.get('appoint'), 'appointed': bool(rec.get('appointed')),
        'revived': bool(rec.get('revived')), 'revives': rec.get('revives') or 0,
        'revived_at': rec.get('revived_at'),
        'open_asks': open_asks(root, server, lead_pane, now, logs) if lead_local else None,
    }


def find_ak():
    """The path of coding-agents-kit's `ak`: on PATH, else `~/.local/bin/ak`
    when that is an executable regular file (a report run over SSH has a
    short PATH). None without one."""
    found = shutil.which('ak')
    if found:
        return found
    path = os.path.join(os.path.expanduser('~'), '.local', *(
        ('share', 'agentkit', 'bin', 'ak.cmd') if winport else ('bin', 'ak')))
    try:
        if stat.S_ISREG(os.stat(path).st_mode) and os.access(path, os.X_OK):
            return path
    except OSError:
        pass
    return None


def run_bounded(argv, timeout, limit, env=None):
    """The standard output of `argv` (no input, errors dropped) when it exits
    0 within `timeout` seconds having printed at most `limit` bytes; else
    None. Never more than `limit` bytes are kept, and the child is killed
    when it is slow or prints too much."""
    if winport:
        code, out = winport.run(argv, None, limit, timeout, env)
        return out if code == 0 else None
    try:
        # Its own session: a slow or talkative child is killed with everything it started.
        proc = subprocess.Popen(list(argv), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.DEVNULL, close_fds=True, start_new_session=True,
                                env=env)
    except (OSError, ValueError):
        return None
    chunks, size, ended = [], 0, False
    deadline = time.monotonic() + timeout
    try:
        fd = proc.stdout.fileno()
        while size <= limit:
            left = deadline - time.monotonic()
            if left <= 0 or not select.select([fd], [], [], left)[0]:
                break
            chunk = os.read(fd, 1 << 16)
            if not chunk:
                ended = True
                break
            chunks.append(chunk)
            size += len(chunk)
        if ended and size <= limit:
            return b''.join(chunks) if proc.wait(max(0.1, deadline - time.monotonic())) == 0 else None
        return None
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    finally:
        try:
            if proc.poll() is None:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)   # the child leads its own group
                except OSError:
                    proc.kill()
            proc.wait(2)
        except (OSError, subprocess.SubprocessError):
            pass
        try:
            proc.stdout.close()
        except OSError:
            pass


def account_stamp(value):
    """(normalised `...Z` stamp to the second, the text it orders by) of an
    ISO-8601 UTC time written with `Z` or `+00:00`, else None."""
    match = ACCOUNT_TS_RE.fullmatch(value) if isinstance(value, str) else None
    if not match:
        return None
    return match.group(1) + 'Z', value[:-1] if value.endswith('Z') else value[:-6]


def _number(value, low, high, whole=False):
    if isinstance(value, bool) or not isinstance(value, int if whole else (int, float)):
        return False
    return low <= value <= high   # a NaN compares false: refused


def session_account(session):
    """(pane or None, order, account) of one `sessions-v1` session, or None
    when anything this module reads in it is not what the contract allows.
    Keys it does not read are ignored, so the kit can add fields."""
    if not isinstance(session, dict):
        return None
    pane = session.get('herdr_pane')
    if pane is not None and not (isinstance(pane, str) and re.fullmatch(PANE_RE, pane)):
        return None
    kind, provider, profile = session.get('kind'), session.get('provider'), session.get('profile')
    if not (isinstance(kind, str) and ACCOUNT_KIND_RE.fullmatch(kind)):
        return None
    if provider is not None and not (isinstance(provider, str) and ACCOUNT_KIND_RE.fullmatch(provider)):
        return None
    if not (isinstance(profile, str) and PROFILE_RE.fullmatch(profile)):
        return None
    # A posture is compared as a string: an unhashable value must not raise.
    if not isinstance(session.get('posture'), str) or session['posture'] not in POSTURES:
        return None
    started = account_stamp(session.get('started_at'))
    if started is None:
        return None
    # The CLI the session runs and whether the kit checked that its process is alive
    # and its own: what ties the reading to the agent in the pane. Absent is unknown.
    cli, verified = session.get('cli'), session.get('pid_verified')
    if cli is not None and not (isinstance(cli, str) and ACCOUNT_KIND_RE.fullmatch(cli)):
        return None
    if verified is not None and not isinstance(verified, bool):
        return None
    account = {'kind': kind, 'profile': profile, 'provider': provider, 'posture': session['posture'],
               'verdict': None, 'headroom_pct': None, 'resets_at': None, 'age_s': None,
               'cli': cli, 'pid_verified': verified is True}
    capacity = session.get('capacity')
    if capacity is not None:
        if not isinstance(capacity, dict):
            return None
        if not isinstance(capacity.get('verdict'), str) or capacity['verdict'] not in VERDICTS:
            return None
        headroom, resets = capacity.get('headroom_pct'), capacity.get('resets_at')
        if headroom is not None and not _number(headroom, 0, 100):
            return None
        if resets is not None:
            resets = account_stamp(resets)
            if resets is None:
                return None
            resets = resets[0]
        if not _number(capacity.get('age_s'), 0, MAX_AGE_S, whole=True):
            return None
        account.update(verdict=capacity['verdict'], headroom_pct=headroom, resets_at=resets,
                       age_s=capacity['age_s'])
    return pane, started[1], account


def parse_sessions(data):
    """{pane id: account} from the bytes `ak ps --json` printed. The answer is
    data: it is checked whole before any of it is used, and one field out of
    the contract refuses all of it ({}). A session with no Herdr pane is
    skipped; of two sessions for one pane the later start wins."""
    return read_sessions(data) or {}


def read_sessions(data):
    """The same, telling a refused answer (None) from a valid `sessions-v1`
    document that lists no session in a Herdr pane ({})."""
    try:
        doc = json.loads(data.decode('utf-8'))
    except (ValueError, UnicodeDecodeError, RecursionError, AttributeError):
        return None
    if not isinstance(doc, dict) or not isinstance(doc.get('schema'), str) \
            or doc['schema'] != SESSIONS_SCHEMA:
        return None
    sessions = doc.get('sessions')
    if not isinstance(sessions, list) or len(sessions) > MAX_SESSIONS:
        return None
    best = {}
    for session in sessions:
        found = session_account(session)
        if found is None:
            return None
        pane, order, account = found
        if pane is not None and (pane not in best or order >= best[pane][0]):
            best[pane] = (order, account)
    return dict((pane, item[1]) for pane, item in best.items())


def accounts():
    """{pane id: account} of this machine's agent sessions, as coding-agents-kit
    reports them (`ak ps --json`, asked once). {} when the kit is missing,
    older, slow, or answers anything but valid `sessions-v1`: an account is
    then unknown, and the report is never failed by it."""
    try:
        ak = find_ak()
        if not ak:
            return {}
        data = run_bounded([ak] + list(AK_PS_ARGV), AK_TIMEOUT, MAX_AK_BYTES)
        return parse_sessions(data) if data is not None else {}
    except Exception:   # the kit is optional: nothing about it may break the report
        return {}


def valid_account(account, strict=True):
    """True for no account, or one as `session_account` builds it. Its profile
    may be null: a report made for another machine's daemon names none, and
    neither does the copy of the map left on other machines. The map
    (`strict` false) may also lack `cli` and `pid_verified` and carry keys
    this version does not know."""
    if account is None:
        return True
    if not isinstance(account, dict) or (strict and set(account) != set(ACCOUNT_KEYS)):
        return False
    kind, provider, profile = account.get('kind'), account.get('provider'), account.get('profile')
    if not (isinstance(kind, str) and ACCOUNT_KIND_RE.fullmatch(kind)):
        return False
    if provider is not None and not (isinstance(provider, str) and ACCOUNT_KIND_RE.fullmatch(provider)):
        return False
    if profile is not None and not (isinstance(profile, str) and PROFILE_RE.fullmatch(profile)):
        return False
    cli, verified = account.get('cli'), account.get('pid_verified')
    if cli is not None and not (isinstance(cli, str) and ACCOUNT_KIND_RE.fullmatch(cli)):
        return False
    if not isinstance(verified, bool) and not (verified is None and not strict):
        return False
    if not isinstance(account.get('posture'), str) or account['posture'] not in POSTURES:
        return False
    verdict, headroom = account.get('verdict'), account.get('headroom_pct')
    resets, age = account.get('resets_at'), account.get('age_s')
    if verdict is None:   # no reading at all
        return headroom is None and resets is None and age is None
    if not isinstance(verdict, str) or verdict not in VERDICTS:
        return False
    if headroom is not None and not _number(headroom, 0, 100):
        return False
    if resets is not None and not (isinstance(resets, str) and TS_RE.fullmatch(resets)):
        return False
    return _number(age, 0, MAX_AGE_S, whole=True)


def clean_panes(panes):
    """{pane id: working directory} with only well-formed entries."""
    out = {}
    if isinstance(panes, dict):
        for pane, cwd in list(panes.items())[:MAX_PANES]:
            if isinstance(pane, str) and re.fullmatch(PANE_RE, pane) and clean_path(cwd):
                out[pane] = cwd
    return out


def store_fleet(root, text):
    """Keep the daemon's merged snapshot where `herdr-peers fleet` reads it:
    <state root>/fleet.json, 0600, replaced atomically. The text must be one
    fleet-v1 JSON object; it is stored as data and never executed. Returns
    `stored`, `unchanged` or `failed`."""
    try:
        if not isinstance(text, str) or len(text.encode('utf-8')) > MAX_FLEET_BYTES:
            return 'failed'
        doc = json.loads(text)
        if not valid_fleet(doc):
            return 'failed'  # the same rule `fleet` and `fleet ui` read with
        os.makedirs(root, 0o700, exist_ok=True)
        path = os.path.join(root, FLEET_FILE)
        if os.path.islink(path):
            return 'failed'
        old = read_small(path, MAX_FLEET_BYTES)
        if old is not None and old.decode('utf-8', 'replace') == text:
            os.utime(path, None)  # still current: only its age is refreshed
            return 'unchanged'
        tmp = '%s.%d.tmp' % (path, os.getpid())
        try:
            fd = open_fd(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            try:
                data = text.encode('utf-8')
                while data:
                    data = data[os.write(fd, data):]
                os.fsync(fd)
            finally:
                os.close(fd)
            replace_file(tmp, path)
        except OSError:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            return 'failed'
        return 'stored'
    except (OSError, ValueError, RecursionError):
        return 'failed'


def _str(v):
    return v is None or isinstance(v, str)


def valid_fleet(doc):
    """True when `doc` has the fleet-v1 shape the watcher reads: every
    container the type it must be, every key a string. A copy of the map can
    come from another machine's daemon: anything else is refused whole."""
    if not isinstance(doc, dict) or doc.get('schema') != FLEET_SCHEMA:
        return False
    if not isinstance(doc.get('machines'), list) or not isinstance(doc.get('daemon', {}), dict):
        return False
    brain = doc.get('daemon', {}).get('brain')
    if brain is not None and not (isinstance(brain, dict) and all(
            _str(brain.get(k)) for k in ('state', 'kind', 'profile', 'pane'))
            and (brain.get('last') is None or (isinstance(brain['last'], dict) and all(
                _str(brain['last'].get(k)) for k in ('case', 'action', 'plan', 'at'))))
            and all(brain.get(k) is None or (isinstance(brain.get(k), int)
                                             and not isinstance(brain.get(k), bool))
                    for k in ('asked_last_hour', 'open_questions'))
            and isinstance(brain.get('excluded', []), list) and len(brain.get('excluded', [])) <= 16
            and all(isinstance(p, str) for p in brain.get('excluded', []))
            and (brain.get('retired') is None or (isinstance(brain['retired'], dict) and all(
                _str(brain['retired'].get(k)) for k in ('why', 'profile', 'at'))))):
        return False
    for m in doc['machines']:
        if not isinstance(m, dict) or not isinstance(m.get('machine'), str) or not _str(m.get('label')):
            return False
        if not isinstance(m.get('agents', []), list) or not isinstance(m.get('plans', []), list):
            return False
        queues = m.get('queues', [])
        if not isinstance(queues, list) or not all(
                isinstance(q, dict) and _str(q.get('repo_root')) and isinstance(q.get('items', []), list)
                and all(isinstance(it, dict) and isinstance(it.get('plan'), str) and _str(it.get('state'))
                        and _str(it.get('lead')) and _str(it.get('after')) and _str(it.get('blocked_reason'))
                        for it in q.get('items', []))
                for q in queues):
            return False
        for a in m.get('agents', []):
            if not isinstance(a, dict) or not isinstance(a.get('pane'), str):
                return False
            if not all(_str(a.get(k)) for k in ('kind', 'state', 'cwd', 'repo_root', 'branch',
                                                 'title', 'state_since')):
                return False
            if not valid_account(a.get('account'), strict=False):
                return False
            roles = a.get('plans', [])
            if not isinstance(roles, list) or not all(
                    isinstance(r, dict) and isinstance(r.get('plan'), str) and _str(r.get('role'))
                    for r in roles):
                return False
        for p in m.get('plans', []):
            if not isinstance(p, dict) or not isinstance(p.get('plan'), str):
                return False
            if not all(_str(p.get(k)) for k in ('class', 'lead', 'repo_root', 'blocker_class',
                                                 'situation', 'state_updated_at')):
                return False
            if p.get('unreadable_reason') not in UNREADABLE_REASONS + (None,) \
                    or not isinstance(p.get('revived', False), bool):
                return False
            for k in ('tasks_done', 'tasks_total', 'epoch'):
                v = p.get(k)
                if v is not None and (not isinstance(v, int) or isinstance(v, bool)):
                    return False
            cur = p.get('current_task')
            if cur is not None and not (isinstance(cur, dict) and _str(cur.get('id'))
                                        and _str(cur.get('title'))):
                return False
            if not _fleet_detail(p.get('detail')):
                return False
        pending = m.get('pending', [])   # absent on a map with no pending plan, or an older daemon's
        if not isinstance(pending, list) or len(pending) > MAX_PENDING:
            return False
        for p in pending:
            if not isinstance(p, dict) or not isinstance(p.get('plan'), str):
                return False
            if not all(_str(p.get(k)) for k in ('class', 'repo_root', 'blocker_class', 'progress',
                                                 'state_updated_at')):
                return False
            for k in ('tasks_done', 'tasks_total'):
                v = p.get(k)
                if v is not None and (not isinstance(v, int) or isinstance(v, bool)):
                    return False
            cur = p.get('current_task')
            if cur is not None and not (isinstance(cur, dict) and _str(cur.get('id'))
                                        and _str(cur.get('title'))):
                return False
            if p.get('approved') not in (True, False, None) \
                    or not isinstance(p.get('began', False), bool) \
                    or not isinstance(p.get('tracked', False), bool):
                return False
            panes = p.get('panes', [])
            if not isinstance(panes, list) or len(panes) > MAX_LIST \
                    or not all(isinstance(x, str) for x in panes):
                return False
            if not _fleet_detail(p.get('detail')):
                return False
    return True


def _fleet_detail(d):
    """A plan detail as the map carries it (a led plan's or a pending one's), or None."""
    if d is None:
        return True
    if not isinstance(d, dict) or not _str(d.get('title')) or not _str(d.get('summary_at')):
        return False
    if not isinstance(d.get('tasks', []), list) or not all(
            isinstance(t, dict) and _str(t.get('id')) and _str(t.get('title'))
            and _str(t.get('status')) for t in d.get('tasks', [])):
        return False
    summary = d.get('summary')
    if summary is not None and not (isinstance(summary, list)
                                    and all(isinstance(x, str) for x in summary)):
        return False
    b = d.get('blocker')
    if b is not None and not (isinstance(b, dict) and _str(b.get('reason'))
                              and _str(b.get('needs'))):
        return False
    first = d.get('tasks_from', 0)
    return isinstance(first, int) and not isinstance(first, bool)


def read_fleet(root=None):
    """(snapshot dict, age in seconds) of the stored fleet file, or (None, None)."""
    path = os.path.join(root or state_root(), FLEET_FILE)
    doc = load_json(path, MAX_FLEET_BYTES)
    if not valid_fleet(doc):
        return None, None
    try:
        return doc, max(0, int(time.time() - os.stat(path).st_mtime))
    except OSError:
        return None, None


PLAN_KEYS = frozenset(('plan', 'server', 'lead', 'epoch', 'succession', 'lanes', 'repo_root',
                       'plan_dir', 'class', 'blocker_class', 'progress', 'state_updated_at',
                       'updated_at', 'lead_in_repo', 'open_asks', 'tasks_done', 'tasks_total',
                       'current_task', 'detail', 'appoint', 'appointed'))
AGENT_KEYS = frozenset(('pane', 'cwd', 'repo_root', 'branch'))


def valid_report(doc):
    """True when `doc` is a well-formed plans-v1 report. The daemon checks
    every answer with this before using a single field of it."""
    if not isinstance(doc, dict) or doc.get('schema') != SCHEMA:
        return False
    if doc.get('state') not in ('ok', 'unknown'):
        return False
    plans, agents = doc.get('plans'), doc.get('agents')
    if not isinstance(plans, list) or not isinstance(agents, list):
        return False
    if len(plans) > MAX_PLANS or len(agents) > MAX_PANES:
        return False
    for plan in plans:
        if not isinstance(plan, dict) or not PLAN_KEYS <= set(plan):
            return False
        if plan.get('appoint') not in APPOINT_GRANTS + (None,) \
                or not isinstance(plan.get('appointed'), bool) \
                or not isinstance(plan.get('revived', False), bool) \
                or not (isinstance(plan.get('revives', 0), int) and not isinstance(plan.get('revives', 0), bool)) \
                or not (plan.get('revived_at') is None or (isinstance(plan['revived_at'], str)
                                                           and TS_RE.fullmatch(plan['revived_at']))):
            return False
        if plan.get('lead_in_repo') not in (True, False, None):
            return False
        if not isinstance(plan.get('plan'), str) or not PLAN_RE.fullmatch(plan['plan']):
            return False
        lead = plan.get('lead')
        if lead is not None and not (isinstance(lead, str) and ADDR_RE.match(lead)):
            return False
        epoch = plan.get('epoch')
        if not isinstance(epoch, int) or isinstance(epoch, bool) or not 1 <= epoch <= MAX_EPOCH:
            return False
        if not valid_addresses(plan.get('succession')) or not valid_addresses(plan.get('lanes')):
            return False
        if plan.get('unreadable_reason') not in UNREADABLE_REASONS + (None,):
            return False
        if plan.get('class') not in ('open', 'blocked', 'completed', 'unreadable'):
            return False
        progress = plan.get('progress')
        if progress is not None and not (isinstance(progress, str)
                                         and re.fullmatch(r'[0-9a-f]{16}', progress)):
            return False
        block = plan.get('blocker_class')
        if block is not None and not (isinstance(block, str) and re.fullmatch(r'C[1-7]', block)):
            return False
        for key in ('tasks_done', 'tasks_total'):
            value = plan.get(key)
            if value is not None and (not isinstance(value, int) or isinstance(value, bool)
                                      or not 0 <= value <= 4096):
                return False
        current = plan.get('current_task')
        if current is not None and not (
                isinstance(current, dict) and set(current) == {'id', 'title'}
                and (current['id'] is None or (isinstance(current['id'], str)
                                               and TASK_ID_RE.fullmatch(current['id'])))
                and (current['title'] is None or (isinstance(current['title'], str)
                                                  and clean_text(current['title']) == current['title']))):
            return False
        if not valid_detail(plan.get('detail')):
            return False
        asks = plan.get('open_asks')
        if asks is not None and (not isinstance(asks, int) or isinstance(asks, bool) or asks < 0):
            return False
        for key in ('repo_root', 'plan_dir'):
            if plan.get(key) is not None and map_path(plan[key]) is None:
                return False
        stamp = plan.get('state_updated_at')
        if stamp is not None and not (isinstance(stamp, str) and TS_RE.fullmatch(stamp)):
            return False
    queues = doc.get('queues', [])
    if not isinstance(queues, list) or len(queues) > MAX_PANES:
        return False
    for q in queues:
        if not isinstance(q, dict) or map_path(q.get('repo_root')) is None \
                or not isinstance(q.get('items'), list) or len(q['items']) > MAX_QUEUE_ITEMS:
            return False
        for it in q['items']:
            if not isinstance(it, dict) or not isinstance(it.get('plan'), str) \
                    or not PLAN_RE.fullmatch(it['plan']) or it.get('state') not in QUEUE_STATES \
                    or it.get('start') not in QUEUE_STARTS or not isinstance(it.get('ready'), bool) \
                    or it.get('approved') not in (True, False, None) \
                    or it.get('class') not in ('open', 'blocked', 'completed', 'unreadable'):
                return False
            if it.get('lead') is not None and not (isinstance(it['lead'], str) and ADDR_RE.match(it['lead'])):
                return False
            if it.get('after') is not None and not (isinstance(it['after'], str) and PLAN_RE.fullmatch(it['after'])):
                return False
            if not valid_line(it.get('blocked_reason'), 120):
                return False
    for agent in agents:
        if not isinstance(agent, dict) or not AGENT_KEYS <= set(agent):
            return False
        if not isinstance(agent.get('pane'), str) or not re.fullmatch(PANE_RE, agent['pane']):
            return False
        if map_path(agent.get('cwd')) is None:
            return False
        if agent.get('repo_root') is not None and map_path(agent['repo_root']) is None:
            return False
        branch = agent.get('branch')
        if branch is not None and not (isinstance(branch, str) and BRANCH_RE.fullmatch(branch)):
            return False
        if not valid_account(agent.get('account')):   # absent in an older report
            return False
    if 'pending' in doc and not valid_pending(doc['pending']):   # absent in an older report
        return False
    return True


def valid_line(value, limit):
    return value is None or (isinstance(value, str) and len(value) <= limit
                             and clean_text(value, limit) == value)


def valid_detail(detail):
    """A plan detail as `plan_detail` builds it, or None."""
    if detail is None:
        return True
    if not isinstance(detail, dict) or set(detail) != {'title', 'tasks', 'tasks_from', 'blocker',
                                                       'summary', 'summary_at'}:
        return False
    first = detail['tasks_from']
    if not isinstance(first, int) or isinstance(first, bool) or not 0 <= first <= 4096:
        return False
    if not valid_line(detail['title'], TITLE_MAX):
        return False
    tasks = detail['tasks']
    if not isinstance(tasks, list) or len(tasks) > MAX_DETAIL_TASKS:
        return False
    for task in tasks:
        if not (isinstance(task, dict) and set(task) == {'id', 'title', 'status'}
                and (task['id'] is None or (isinstance(task['id'], str) and TASK_ID_RE.fullmatch(task['id'])))
                and valid_line(task['title'], TITLE_MAX)
                and (task['status'] is None or task['status'] in STATUS_KEYS)):
            return False
    block = detail['blocker']
    if block is not None and not (isinstance(block, dict) and set(block) == {'reason', 'needs', 'resolver'}
                                  and block['resolver'] in (None, 'lead', 'human')
                                  and valid_line(block['reason'], SUMMARY_LINE_MAX)
                                  and valid_line(block['needs'], SUMMARY_LINE_MAX)):
        return False
    summary = detail['summary']
    if summary is not None and not (isinstance(summary, list) and len(summary) <= SUMMARY_LINES
                                    and all(valid_line(l, SUMMARY_LINE_MAX) and l for l in summary)):
        return False
    stamp = detail['summary_at']
    return stamp is None or (isinstance(stamp, str) and TS_RE.fullmatch(stamp) is not None)


def inside(base, *parts):
    """The path of `parts` under `base` when no symlink on the way leaves `base`
    (each component resolves to itself), else None."""
    if not base:
        return None
    path = os.path.join(base, *parts)
    try:
        real_base = os.path.realpath(base)
        real = os.path.realpath(path)
    except OSError:
        return None
    return path if real == os.path.join(real_base, *parts) else None


def live_contract_id(plan_dir):
    """The id of the plan's live contract (the highest revision under
    `contracts/`, else `contract.json`): the SHA-256 of its canonical form
    without the id. None when there is none to read, or when it carries a
    stamped id that is not that digest (a contract changed in place)."""
    best = None
    chain = os.path.join(plan_dir, 'contracts')
    if os.path.isdir(chain) and not os.path.islink(chain):
        try:
            names = sorted(os.listdir(chain))[:MAX_CONTRACTS]
        except OSError:
            return None
        for name in names:
            if not name.endswith('.json'):
                continue
            doc = load_json(os.path.join(chain, name), MAX_CONTRACT_BYTES)
            if isinstance(doc, dict) and isinstance(doc.get('revision', 0), int) and not isinstance(
                    doc.get('revision', 0), bool) and (best is None or doc.get('revision', 0) > best.get('revision', 0)):
                best = doc
    if best is None:
        best = load_json(os.path.join(plan_dir, 'contract.json'), MAX_CONTRACT_BYTES)
    if not isinstance(best, dict):
        return None
    # The contract's identity as the plan tool defines it: the SHA-256 of its
    # canonical bytes without the `contract_id` field. A stamped id is believed
    # only when it is that digest: a contract edited in place under its old
    # stamp has no identity an approval could cite.
    body = dict((k, v) for k, v in best.items() if k != 'contract_id')
    try:
        computed = hashlib.sha256(json.dumps(body, sort_keys=True, separators=(',', ':'))
                                  .encode('utf-8')).hexdigest()
    except (TypeError, ValueError, RecursionError):
        return None
    stamped = best.get('contract_id')
    if stamped is not None and stamped != computed:
        return None
    return computed


def plan_markdown_digest(plan_dir):
    """SHA-256 over the plan's own markdown files (`*.md` directly in the plan
    directory, by name), as the plan tool digests what was approved. None
    when there is none or one cannot be read as a regular file."""
    try:
        names = sorted(n for n in os.listdir(plan_dir) if n.endswith('.md'))
    except OSError:
        return None
    if not names or len(names) > MAX_CONTRACTS:
        return None
    digest = hashlib.sha256()
    for name in names:
        if os.path.isdir(os.path.join(plan_dir, name)):
            continue
        data = read_small(os.path.join(plan_dir, name), MAX_CONTRACT_BYTES)
        if data is None:
            return None
        digest.update(data)
    return digest.hexdigest()


_JOURNALS = {}


def journal_facts(plan_dir):
    """(last approval-or-amendment event, a task was started) from the plan's
    journal, or None when there is no readable journal. Kept per file
    identity, size and change time: a journal is read again only when it
    changed."""
    path = os.path.join(plan_dir, 'journal.ndjson')
    try:
        fd = open_fd(path, os.O_RDONLY)
    except OSError:
        return None
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_JOURNAL_BYTES:
            return None
        key = (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns)
        hit = _JOURNALS.get(path)
        if hit and hit[0] == key:
            return hit[1]
        last, started = None, False
        with os.fdopen(fd, 'rb') as fh:
            fd = None
            for line in fh:
                if b'"approval"' not in line and b'"amendment"' not in line and b'"task_start"' not in line:
                    continue
                try:
                    event = json.loads(line.decode('utf-8'))
                except (ValueError, UnicodeDecodeError, RecursionError):
                    continue
                if not isinstance(event, dict):
                    continue
                if event.get('type') in ('approval', 'amendment'):
                    last = event
                elif event.get('type') == 'task_start':
                    started = True
    except OSError:
        return None
    finally:
        if fd is not None:
            os.close(fd)
    if len(_JOURNALS) >= MAX_QUEUE_ITEMS * 4:
        _JOURNALS.clear()
    _JOURNALS[path] = (key, (last, started))
    return last, started


def plan_approved(plan_dir, began=False):
    """True when the plan's last approval-or-amendment journal event is an
    approval citing the plan's live contract id and the digest of its
    markdown as they are now (an edit or amendment after the approval voids
    it); False when it is not; None when there is no readable journal (a v5
    plan, say). A process that can write the plan's files can still forge a
    matching approval: the plan tool's own start gate checks it again.

    For a plan that `began`, the digest is not asked for: executing a plan
    rewrites the very markdown that was digested (its progress header, its
    task list, its completion logs), so no begun plan could match. Its
    approval is then bound to the live contract id alone — what the plan
    tool's own start gate checks at every task start. An amendment after
    the approval, or a changed contract, still voids it."""
    facts = journal_facts(plan_dir)
    if facts is None:
        return None
    last = facts[0]
    if not last or last.get('type') != 'approval':
        return False
    cid = live_contract_id(plan_dir)
    if not cid or last.get('contract_id') != cid:
        return False
    return bool(began) or last.get('plan_digest') == plan_markdown_digest(plan_dir)


def plan_started(plan_dir, state):
    """True when the plan already began: a task left pending in its state, or
    a task start in its journal."""
    tasks = state.get('tasks') if isinstance(state, dict) else None
    if isinstance(tasks, list) and any(isinstance(t, dict) and t.get('status') not in (None, 'pending')
                                       for t in tasks):
        return True
    facts = journal_facts(plan_dir) if plan_dir else None
    return bool(facts and facts[1])


def valid_queue(doc):
    """True when `doc` is a dwp-queue-v1 document the daemon may read."""
    if not isinstance(doc, dict) or doc.get('schema') != QUEUE_SCHEMA:
        return False
    if not isinstance(doc.get('parallel', False), bool):
        return False
    items = doc.get('items')
    if not isinstance(items, list) or len(items) > MAX_QUEUE_ITEMS:
        return False
    seen = set()
    for item in items:
        if not isinstance(item, dict):
            return False
        plan = item.get('plan')
        if not isinstance(plan, str) or not PLAN_RE.fullmatch(plan) or '/' in plan or plan in seen:
            return False
        seen.add(plan)
        after = item.get('after')
        if after is not None and not (isinstance(after, str) and PLAN_RE.fullmatch(after) and '/' not in after):
            return False
        if item.get('state') not in QUEUE_STATES or item.get('start', 'prompt-lead') not in QUEUE_STARTS:
            return False
        lead = item.get('lead')
        if lead is not None and not (isinstance(lead, str) and ADDR_RE.match(lead)):
            return False
    return True


def read_queue(base):
    """(state, queue) of the repository's queue file (the `.dwp`, `queue.json` path
    components under `base`): ('none', None) without
    one; ('invalid', None) when it is not a regular file of at most 64 KiB
    with the dwp-queue-v1 shape, or a symlink on the way leaves the
    repository; ('ok', {...}) with each item judged."""
    if not base or not os.path.lexists(os.path.join(base, '.dwp', 'queue.json')):
        return 'none', None
    path = inside(base, '.dwp', 'queue.json')
    doc = load_json(path, MAX_QUEUE_BYTES) if path else None
    if not valid_queue(doc):
        return 'invalid', None
    items, open_now = [], False
    facts = {}
    for item in doc['items']:
        plan = item['plan']
        path = plan_state_path(base, plan)
        state = load_json(path, MAX_STATE_BYTES) if path else None
        plan_dir = inside(base, '.dwp', 'plans', plan)
        if plan_dir and not os.path.isdir(plan_dir):
            plan_dir = None
        cls = classify(state)[0] if state is not None else 'unreadable'
        started = item['state'] == 'queued' and plan_started(plan_dir, state)
        facts[plan] = (cls, plan_dir, started)
        # A plan the queue still lists as queued but which already began (the
        # lead has not marked it yet, or the daemon restarted) is running too.
        if (item['state'] == 'started' and cls in ('open', 'blocked')) or (started and cls != 'completed'):
            open_now = True
    for item in doc['items']:
        plan = item['plan']
        cls, plan_dir, started = facts[plan]
        approved = plan_approved(plan_dir) if plan_dir else None
        after = item.get('after')
        after_done = after is None or (facts[after][0] if after in facts else classify(
            load_json(plan_state_path(base, after), MAX_STATE_BYTES)
            if plan_state_path(base, after) else None)[0]) == 'completed'
        blocked = None
        if item['state'] == 'queued':
            if started:
                blocked = 'started, queue not updated'
            elif not after_done:
                blocked = 'waiting for %s' % after
            elif open_now and not doc.get('parallel'):
                blocked = 'another plan of this repository is running'
            elif approved is not True:
                blocked = 'not approved' if approved is False else 'approval not readable'
            elif item.get('start', 'prompt-lead') == 'launch':
                blocked = 'launch is not available yet'
            elif not item.get('lead'):
                blocked = 'no lead named'
        items.append({'plan': plan, 'after': after, 'state': item['state'], 'lead': item.get('lead'),
                      'start': item.get('start', 'prompt-lead'), 'class': cls,
                      'approved': approved,
                      'ready': item['state'] == 'queued' and blocked is None,
                      'blocked_reason': blocked})
    return 'ok', {'repo_root': base, 'parallel': bool(doc.get('parallel')), 'items': items}


def check_queue_leads(queue, plans, panes, git):
    """A ready item's lead must work in the queue's repository and must not
    lead, succeed or work on another open plan; otherwise the item waits,
    with the reason."""
    base_common = git.common_dir(queue['repo_root'])
    for item in queue['items']:
        if not item['ready']:
            continue
        match = ADDR_RE.match(item.get('lead') or '')
        if not match or match.group(1) != 'local':
            continue
        pane = match.group(2)
        if pane not in panes:
            # Its directory is unknown here: fail closed, never skip the check.
            item['ready'], item['blocked_reason'] = False, 'lead directory unknown'
            continue
        mine = git.common_dir(panes[pane])
        if mine and base_common:
            elsewhere = mine != base_common
        else:
            elsewhere = git.lookup(panes[pane])[0] != queue['repo_root']
        if elsewhere:
            item['ready'], item['blocked_reason'] = False, 'lead works elsewhere'
            continue
        for plan in plans:
            if plan.get('class') not in ('open', 'blocked') \
                    or plan['plan'].rsplit('/', 1)[-1] == item['plan']:
                continue
            if item['lead'] in [plan.get('lead')] + list(plan.get('succession') or []) \
                    + list(plan.get('lanes') or []):
                item['ready'], item['blocked_reason'] = False, 'lead busy with another plan'
                break


def stamp_of(seconds):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(seconds))


def seconds_of(stamp):
    """Epoch seconds of a `...Z` stamp to the second, or None."""
    if not isinstance(stamp, str) or not TS_RE.fullmatch(stamp):
        return None
    try:
        return calendar.timegm(time.strptime(stamp[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, OverflowError):
        return None


def read_known_repos(root, now=None):
    """{canonical repository path: last seen (epoch seconds)} from
    <root>/known-repos.json, without the entries older than 30 days. {} when
    there is no file or it is not one this report trusts: this user's regular
    file with one link, unreadable to group and others, opened without
    following a symlink, bounded, of the exact shape."""
    return _known_repos_file(root, now)[0]


def _known_repos_file(root, now=None):
    """(repositories, as_stored): `as_stored` is False when the file is
    missing, not trusted, or holds entries that have expired — the daemon's
    pass then writes it again."""
    now = time.time() if now is None else now
    path = os.path.join(root, KNOWN_REPOS_FILE)
    try:
        fd = open_fd(path, os.O_RDONLY | getattr(os, 'O_NONBLOCK', 0))
    except OSError:
        return {}, False
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_KNOWN_BYTES or info.st_nlink != 1 \
                or not trusted_fd(fd, info, 0o077):
            return {}, False
        data = b''
        while len(data) <= MAX_KNOWN_BYTES:
            chunk = os.read(fd, 1 << 16)
            if not chunk:
                break
            data += chunk
    except OSError:
        return {}, False
    finally:
        os.close(fd)
    try:
        doc = json.loads(data.decode('utf-8'))
    except (ValueError, UnicodeDecodeError, RecursionError):
        return {}, False
    if not isinstance(doc, dict) or set(doc) != {'schema', 'repos'} \
            or doc['schema'] != KNOWN_REPOS_SCHEMA or not isinstance(doc['repos'], list) \
            or len(doc['repos']) > MAX_KNOWN_REPOS:
        return {}, False
    out = {}
    for item in doc['repos']:
        if not isinstance(item, dict) or set(item) != {'path', 'seen_at'} \
                or clean_path(item['path']) is None or item['path'] in out:
            return {}, False
        seen = seconds_of(item['seen_at'])
        if seen is None:
            return {}, False
        if now - KNOWN_REPO_WINDOW <= seen <= now + 86400:
            out[item['path']] = seen
    return out, len(out) == len(doc['repos'])


def store_known_repos(root, repos):
    """Write {path: last seen} as <root>/known-repos.json: a new 0600 file
    moved into place, never through a symlink, the 128 most recently seen.
    True when written."""
    kept = sorted(repos.items(), key=lambda kv: (-kv[1], kv[0]))[:MAX_KNOWN_REPOS]
    doc = {'schema': KNOWN_REPOS_SCHEMA,
           'repos': [{'path': path, 'seen_at': stamp_of(seen)} for path, seen in sorted(kept)]}
    data = json.dumps(doc, sort_keys=True).encode('utf-8')
    if len(data) > MAX_KNOWN_BYTES:
        return False
    path = os.path.join(root, KNOWN_REPOS_FILE)
    tmp = '%s.%d.tmp' % (path, os.getpid())
    try:
        os.makedirs(root, 0o700, exist_ok=True)
        if os.path.islink(path):
            os.unlink(path)   # a link is never written through: it is replaced
        fd = open_fd(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        try:
            left = data
            while left:
                left = left[os.write(fd, left):]
        finally:
            os.close(fd)
        replace_file(tmp, path)
        return True
    except OSError:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        return False


def known_repos(root, tops, now=None, remember=False):
    """The repositories whose plans directories the report looks at: the ones
    the listed agents work in now (`tops`), then the ones the file remembers
    from the last 30 days. With `remember` — the daemon's own pass on its own
    machine — the file is brought up to date; otherwise nothing is written."""
    now = time.time() if now is None else now
    current = []
    for top in tops:
        try:
            real = os.path.realpath(top) if clean_path(top) else None
        except OSError:
            real = None
        if real and clean_path(real) and real not in current:
            current.append(real)
    remembered, as_stored = _known_repos_file(root, now)
    if remember:
        merged = dict(remembered)
        # Seen now; a stamp is refreshed only once an hour so an idle fleet rewrites nothing.
        changed = not as_stored
        for real in current:
            if now - merged.get(real, 0) >= 3600:
                merged[real] = int(now)
                changed = True
        if changed:
            store_known_repos(root, merged)
        remembered = merged
    older = sorted((p for p in remembered if p not in current), key=lambda p: (-remembered[p], p))
    return (current + older)[:MAX_KNOWN_REPOS]


def tracked_plans(base):
    """The case-folded names of the plan directories of `base` that git tracks
    anything of, or None when git cannot say — or when the plans directory
    itself, or a directory above it, came through git as a submodule — and
    then every plan counts as tracked. The index is asked without regard to
    case: on a case-insensitive file system a plan committed under another
    spelling of the plans directory is the same directory."""
    out = run_bounded(list(GIT_BASE) + ['-C', base, 'ls-files', '-s', '-z', '--', ':(icase).dwp'],
                      GIT_TIMEOUT, MAX_TRACKED_BYTES, env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'))
    if out is None:
        return None
    names = set()
    for raw in out.split(b'\0'):
        if not raw:
            continue
        meta, tab, path = raw.decode('utf-8', 'replace').partition('\t')
        if not tab:
            return None   # not the index format this reads: when in doubt, tracked
        parts = [part.casefold() for part in path.split('/')]
        if parts[0] != '.dwp':
            continue
        gitlink = meta.split(' ', 1)[0] == '160000'
        if gitlink and (len(parts) == 1 or (len(parts) == 2 and parts[1] == 'plans')):
            return None   # the plans directory itself arrived as a submodule
        if len(parts) >= 3 and parts[1] == 'plans':
            names.add(parts[2])
    return names


def plan_in_tree(plan_dir, base):
    """True when git places `plan_dir` in the working tree `base` itself — not in
    a repository of its own nested inside it, nor in a submodule. False when it
    is elsewhere or git cannot say."""
    out = run_bounded(list(GIT_BASE) + ['-C', plan_dir, 'rev-parse', '--show-toplevel'],
                      GIT_TIMEOUT, 8192, env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'))
    if out is None:
        return False
    try:
        top = os.path.realpath(out.decode('utf-8').rstrip('\n'))
    except (UnicodeDecodeError, OSError, ValueError):
        return False
    return top == base


def journal_tail(plan_dir):
    """(size, time of its last event in epoch seconds or None, its own change
    time) of the plan's journal, read from its last 64 KiB without following a
    symlink; None when there is no readable journal. The journal moves at every
    task start, gate and observation, also while the state file stands still."""
    path = os.path.join(plan_dir, 'journal.ndjson')
    try:
        fd = open_fd(path, os.O_RDONLY)
    except OSError:
        return None
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_JOURNAL_BYTES:
            return None
        os.lseek(fd, max(0, info.st_size - 65536), os.SEEK_SET)
        data = b''
        while len(data) < 65536:
            chunk = os.read(fd, 65536 - len(data))
            if not chunk:
                break
            data += chunk
    except OSError:
        return None
    finally:
        os.close(fd)
    last = None
    for line in reversed(data.split(b'\n')):
        if not line.strip():
            continue
        try:
            event = json.loads(line.decode('utf-8'))
        except (ValueError, UnicodeDecodeError, RecursionError):
            break   # a cut or unreadable last line says nothing
        if isinstance(event, dict):
            last = seconds_of(event.get('ts'))
        break
    return info.st_size, last, info.st_mtime


def plan_moved(state, state_mtime, tail):
    """When a pending plan last moved (epoch seconds): the later of its journal's
    last event and its state's own `updated_at` — never later than the files
    that say so were themselves changed. A plan that states neither is as old
    as its state file."""
    stated = []
    if isinstance(state, dict):
        own = seconds_of(state.get('updated_at'))
        if own is not None:
            stated.append(own)
    newest = state_mtime
    if tail is not None:
        if tail[1] is not None:
            stated.append(tail[1])
        newest = max(newest, tail[2])
    if not stated:
        return state_mtime
    return min(max(stated), newest)


def pending_in(base, led, panes_by_top, git, now):
    """The pending plans of one repository: plan directories whose state is
    open or blocked, changed in the last 14 days, that no lead record names.
    Read only, bounded, and nothing reached through a symlink that leaves
    the repository."""
    plans_dir = inside(base, '.dwp', 'plans')
    if not plans_dir or not os.path.isdir(plans_dir) or git.lookup(base)[0] is None \
            or os.path.realpath(git.lookup(base)[0]) != base:
        return []
    names = []
    with os.scandir(plans_dir) as entries:
        for count, entry in enumerate(entries):
            if count >= MAX_PENDING_ENTRIES:
                break
            if PLAN_RE.fullmatch(entry.name) and '/' not in entry.name \
                    and entry.is_dir(follow_symlinks=False):
                names.append(entry.name)
    found, tracked = [], False
    for name in sorted(names):
        if (base, name) in led or (None, name) in led:
            continue
        path = plan_state_path(base, name)
        if not path:
            continue
        try:
            changed = os.stat(path).st_mtime
        except OSError:
            continue
        if changed < now - PENDING_WINDOW:
            continue
        state = load_json(path, MAX_STATE_BYTES)
        cls, block_class, progress = classify(state)
        if cls not in ('open', 'blocked'):
            continue
        if tracked is False:
            tracked = tracked_plans(base)   # asked once per repository, and only when a plan is pending
        plan_dir = os.path.dirname(path)
        done, total, current = task_progress(state)
        tail = journal_tail(plan_dir)
        moved = plan_moved(state, changed, tail)
        if moved < now - PENDING_WINDOW:
            continue   # its file was touched; the plan itself has not moved for 14 days
        # Began: a task start in its journal — the plan tool's own record, not a status
        # anybody can write into the state file.
        facts = journal_facts(plan_dir)
        began = bool(facts and facts[1])
        # Its progress as the daemon compares it: the state's digest and the journal's
        # size, so a plan whose journal grows while its state file lags is seen to move.
        progress = hashlib.sha256(('%s:%s' % (progress, tail[0] if tail else '-'))
                                  .encode('ascii')).hexdigest()[:16]
        found.append({
            'plan': name, 'repo_root': base, 'plan_dir': plan_dir, 'class': cls,
            'blocker_class': block_class, 'progress': progress,
            'state_updated_at': stamp_of(moved), 'tasks_done': done, 'tasks_total': total,
            # A begun plan: approved by its live contract id (its markdown is rewritten as it
            # executes); one that has not begun: by contract id and markdown digest.
            'current_task': current, 'approved': plan_approved(plan_dir, began),
            'began': began,
            # Tracked: git holds something of it (asked without regard to case), or it does
            # not sit in this working tree itself (a nested repository, a submodule), or
            # git could not say. When in doubt, tracked.
            'tracked': tracked is None or name.casefold() in tracked or not plan_in_tree(plan_dir, base),
            'panes': sorted(panes_by_top.get(base, []))[:MAX_LIST],
            'detail': plan_detail(state, plan_dir),
        })
    return found


def pending_plans(root, plans, agents, git, now=None, remember=False):
    """Every pending plan of the known repositories, the most recently
    changed first, at most MAX_PENDING. One repository that cannot be read
    never fails the report."""
    now = time.time() if now is None else now
    panes_by_top = {}
    for agent in agents:
        top = agent.get('repo_root')
        if top:
            try:
                panes_by_top.setdefault(os.path.realpath(top), []).append(agent['pane'])
            except OSError:
                pass
    # A led plan is §5.1's: by its resolved directory, else by its record's repository,
    # else (a record that names no place) by its id anywhere.
    led = set()
    for plan in plans:
        name = plan['plan'].rsplit('/', 1)[-1]
        bases = []
        if plan.get('plan_dir'):
            bases.append(os.path.dirname(os.path.dirname(os.path.dirname(plan['plan_dir']))))
        if plan.get('repo_root'):
            bases.append(plan['repo_root'])
        for base in bases:
            try:
                led.add((os.path.realpath(base), name))
            except OSError:
                pass
        if not bases:
            led.add((None, name))
    found = []
    for base in known_repos(root, [a.get('repo_root') for a in agents if a.get('repo_root')],
                            now, remember):
        try:
            found.extend(pending_in(base, led, panes_by_top, git, now))
        except Exception:   # noqa: BLE001 - one repository never fails the report
            continue
    found.sort(key=lambda p: (p['state_updated_at'], p['repo_root'], p['plan']), reverse=True)
    return found[:MAX_PENDING]


def valid_pending(items):
    """True when `items` is a pending list as `pending_plans` builds it."""
    if not isinstance(items, list) or len(items) > MAX_PENDING:
        return False
    seen = set()
    for p in items:
        if not isinstance(p, dict) or set(p) != PENDING_KEYS:
            return False
        if not isinstance(p['plan'], str) or not PLAN_RE.fullmatch(p['plan']) or '/' in p['plan']:
            return False
        if map_path(p['repo_root']) is None or map_path(p['plan_dir']) is None \
                or p['plan_dir'] != path_join(p['repo_root'], '.dwp', 'plans', p['plan']):
            return False
        if (p['repo_root'], p['plan']) in seen:
            return False
        seen.add((p['repo_root'], p['plan']))
        if p['class'] not in ('open', 'blocked'):
            return False
        if p['blocker_class'] is not None and not (isinstance(p['blocker_class'], str)
                                                   and CLASS_RE.fullmatch(p['blocker_class'])):
            return False
        if not (isinstance(p['progress'], str) and re.fullmatch(r'[0-9a-f]{16}', p['progress'])):
            return False
        if not (isinstance(p['state_updated_at'], str) and TS_RE.fullmatch(p['state_updated_at'])):
            return False
        for key in ('tasks_done', 'tasks_total'):
            value = p[key]
            if value is not None and (not isinstance(value, int) or isinstance(value, bool)
                                      or not 0 <= value <= 4096):
                return False
        if not valid_current(p['current_task']):
            return False
        if p['approved'] not in (True, False, None) or not isinstance(p['began'], bool) \
                or not isinstance(p['tracked'], bool):
            return False
        panes = p['panes']
        if not isinstance(panes, list) or len(panes) > MAX_LIST or not all(
                isinstance(x, str) and re.fullmatch(PANE_RE, x) for x in panes):
            return False
        if not valid_detail(p['detail']):
            return False
    return True


def valid_current(current):
    return current is None or (
        isinstance(current, dict) and set(current) == {'id', 'title'}
        and (current['id'] is None or (isinstance(current['id'], str)
                                       and TASK_ID_RE.fullmatch(current['id'])))
        and (current['title'] is None or (isinstance(current['title'], str)
                                          and clean_text(current['title']) == current['title'])))


def report(panes=None, root=None, now=None, servers=None, profiles=True, remember=False):
    """The plans-v1 report of this machine. `panes` maps a pane id to its
    working directory, as Herdr lists them; it lets the report resolve each
    agent's repository and a plan kept in a linked worktree. With `profiles`
    false — a report that leaves this machine — no account names its profile.
    With `remember` — only the daemon's own pass on its own machine — the
    repositories seen are kept in known-repos.json; without it the report
    reads that file when it is there and writes nothing."""
    root = root or state_root()
    panes = clean_panes(panes)
    git = Git()
    out = {'schema': SCHEMA, 'report_version': REPORT_VERSION,
           'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)),
           'state': 'ok', 'reason': None, 'plans': [], 'agents': [], 'queues': [], 'pending': []}
    try:
        found = lead_records(root, servers)
    except OSError as exc:
        out['state'], out['reason'] = 'unknown', 'state root unreadable (%s)' % type(exc).__name__
        found = []
    logs = {}
    for server, rec in newest_per_plan(found):
        out['plans'].append(describe_plan(root, server, rec, panes, git, now, logs))
    known = accounts() if panes else {}   # one `ak ps --json` per report; {} when the kit cannot say
    if not profiles:
        known = dict((pane, dict(account, profile=None)) for pane, account in known.items())
    for pane in sorted(panes):
        top, branch = git.lookup(panes[pane])
        out['agents'].append({'pane': pane, 'cwd': panes[pane], 'repo_root': top, 'branch': branch,
                              'account': known.get(pane)})
    # Each repository this machine knows (lead records, agents' directories) may keep a
    # queue of plans; the pack writes it, the daemon only reads it.
    roots = []
    for item in out['plans'] + out['agents']:
        for key in ('repo_root',):
            if item.get(key) and item[key] not in roots:
                roots.append(item[key])
    out['queues'] = []
    for base in roots[:MAX_PANES]:
        qstate, queue = read_queue(base)
        if qstate == 'ok':
            check_queue_leads(queue, out['plans'], panes, git)
            out['queues'].append(queue)
        elif qstate == 'invalid':
            out['queues'].append({'repo_root': base, 'parallel': False, 'items': [], 'invalid': True})
    if out['state'] == 'ok':   # with unknown lead records a plan cannot be called unled
        try:
            out['pending'] = pending_plans(root, out['plans'], out['agents'], git, now, remember)
        except Exception:   # noqa: BLE001 - the pending scan never fails the report
            out['pending'] = []
    return out


def decoded(encoded):
    """The text behind a base64 string, or None. Data only."""
    if not encoded:
        return None
    try:
        return base64.b64decode(encoded.encode('ascii'), validate=True).decode('utf-8')
    except (ValueError, UnicodeError):
        return None


def main(encoded=None, fleet=None):
    """Print the report as one JSON line. `encoded` is base64 of the JSON
    {pane: cwd} map and `fleet` base64 of the daemon's snapshot to keep on
    this machine; both are decoded as data and nothing in them is executed."""
    panes = None
    text = decoded(encoded)
    if text is not None:
        try:
            panes = json.loads(text)
        except (ValueError, RecursionError):
            panes = None
    # This entry is the one a daemon on another machine runs: profile names stay here.
    out = report(panes, profiles=False)
    snapshot = decoded(fleet)
    if snapshot is not None:
        out['fleet'] = store_fleet(state_root(), snapshot)
    sys.stdout.write(json.dumps(out, sort_keys=True) + '\n')
    return 0


PANES_B64 = None  # replaced by the daemon when it sends this file to another machine
FLEET_B64 = None  # replaced by the daemon when it sends this file to another machine

if __name__ == '__main__':
    sys.exit(main(PANES_B64 or (sys.argv[1] if len(sys.argv) > 1 else None), FLEET_B64))
