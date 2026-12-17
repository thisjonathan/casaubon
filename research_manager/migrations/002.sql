CREATE TABLE packets (
 task TEXT REFERENCES tasks(id), revision INTEGER NOT NULL, digest TEXT NOT NULL,
 body TEXT NOT NULL, created TEXT NOT NULL, PRIMARY KEY(task,revision)
);
INSERT INTO packets SELECT id,revision,digest,packet,strftime('%Y-%m-%dT%H:%M:%SZ','now')
 FROM tasks WHERE packet IS NOT NULL;
