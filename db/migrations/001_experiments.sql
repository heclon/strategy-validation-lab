CREATE TABLE experiment (
  id          serial PRIMARY KEY,
  seed        bigint NOT NULL,
  n_rules     integer NOT NULL,
  n_bars      integer NOT NULL,
  edge        double precision NOT NULL DEFAULT 0,
  created_at  timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE rule_result (
  experiment_id  integer NOT NULL REFERENCES experiment (id) ON DELETE CASCADE,
  rule_id        integer NOT NULL,
  mean_return    double precision NOT NULL,
  adjusted_p     double precision,
  PRIMARY KEY (experiment_id, rule_id)
);
