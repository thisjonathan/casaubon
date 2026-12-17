CREATE TABLE campaigns (
 id TEXT PRIMARY KEY, definition TEXT NOT NULL, hash TEXT NOT NULL,
 base_oid TEXT NOT NULL, branch TEXT, original_status TEXT,
 policy TEXT NOT NULL, limits TEXT NOT NULL, deadline REAL, started REAL,
 calls_reserved INTEGER NOT NULL DEFAULT 0, status TEXT NOT NULL DEFAULT 'open',
 stop_reason TEXT, adapter TEXT, created TEXT NOT NULL
);
CREATE TABLE tasks (
 seq INTEGER PRIMARY KEY, id TEXT UNIQUE, campaign TEXT NOT NULL REFERENCES campaigns,
 seed TEXT, parent TEXT REFERENCES tasks(id), depth INTEGER NOT NULL,
 role TEXT NOT NULL, question TEXT NOT NULL, acceptance TEXT NOT NULL,
 inputs TEXT NOT NULL, dedupe_key TEXT NOT NULL, priority INTEGER NOT NULL,
 base_oid TEXT NOT NULL, scope TEXT NOT NULL, state TEXT NOT NULL,
 revision INTEGER NOT NULL DEFAULT 1, stale INTEGER NOT NULL DEFAULT 0,
 reason TEXT, retry_at REAL, candidate_oid TEXT, packet TEXT, digest TEXT,
 UNIQUE(campaign,seed), UNIQUE(campaign,dedupe_key)
);
CREATE TABLE dependencies (
 task TEXT REFERENCES tasks(id), prerequisite TEXT REFERENCES tasks(id),
 required_revision INTEGER NOT NULL, evidence_hash TEXT, PRIMARY KEY(task,prerequisite)
);
CREATE TABLE attempts (
 id INTEGER PRIMARY KEY, task TEXT NOT NULL REFERENCES tasks(id), revision INTEGER NOT NULL,
 purpose TEXT NOT NULL, ordinal INTEGER NOT NULL, state TEXT NOT NULL, run_nonce TEXT NOT NULL UNIQUE,
 base_oid TEXT NOT NULL, worktree TEXT UNIQUE, pid INTEGER, process_identity TEXT,
 heartbeat REAL, deadline REAL, exit INTEGER, reason TEXT, result_hash TEXT,
 candidate_oid TEXT, receipt TEXT, created TEXT NOT NULL,
 UNIQUE(task,revision,purpose,ordinal)
);
CREATE UNIQUE INDEX one_active ON attempts(task)
 WHERE state IN ('claimed','running','checking','cancelling');
CREATE TABLE checks (
 attempt INTEGER REFERENCES attempts, profile TEXT, argv TEXT, status TEXT, details TEXT,
 elapsed REAL, PRIMARY KEY(attempt,profile)
);
CREATE TABLE artifacts (
 attempt INTEGER REFERENCES attempts, kind TEXT, relative_path TEXT, size INTEGER, sha256 TEXT,
 PRIMARY KEY(attempt,relative_path)
);
CREATE TABLE decisions (
 task TEXT REFERENCES tasks(id), revision INTEGER, packet_digest TEXT,
 action TEXT, author TEXT, note TEXT, timestamp TEXT, PRIMARY KEY(task,revision)
);
CREATE TABLE events (
 seq INTEGER PRIMARY KEY, campaign TEXT REFERENCES campaigns, task TEXT REFERENCES tasks(id),
 attempt INTEGER REFERENCES attempts, kind TEXT NOT NULL, utc TEXT NOT NULL, payload TEXT NOT NULL
);
CREATE INDEX campaign_events ON events(campaign,seq);
CREATE TABLE suggestions (
 attempt INTEGER REFERENCES attempts, proposal TEXT, reason TEXT, child TEXT REFERENCES tasks(id)
);
