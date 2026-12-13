CREATE TABLE experiment (
  id          integer PRIMARY KEY,
  seed        integer NOT NULL,
  n_rules     integer NOT NULL,
  n_bars      integer NOT NULL,
  edge        real NOT NULL DEFAULT 0,
  created_at  text NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE rule_result (
  experiment_id  integer NOT NULL REFERENCES experiment (id) ON DELETE CASCADE,
  rule_id        integer NOT NULL,
  mean_return    real NOT NULL,
  adjusted_p     real,
  PRIMARY KEY (experiment_id, rule_id)
);
