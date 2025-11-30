-- Create habits table
CREATE TABLE IF NOT EXISTS habits (
    id text PRIMARY KEY,
    name text NOT NULL,
    description text,
    emoji text,
    metaphor text,
    coins integer DEFAULT 5,
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now()
);

-- Create habit_logs table
CREATE TABLE IF NOT EXISTS habit_logs (
    id serial PRIMARY KEY,
    habit_id text REFERENCES habits(id),
    date date NOT NULL,
    completed boolean DEFAULT false,
    notes text,
    created_at timestamp with time zone DEFAULT now()
);

-- Create pre_match_checks table
CREATE TABLE IF NOT EXISTS pre_match_checks (
    id serial PRIMARY KEY,
    date date NOT NULL UNIQUE,
    mood integer CHECK (mood >= 1 AND mood <= 10),
    energy integer CHECK (energy >= 1 AND energy <= 10),
    focus integer CHECK (focus >= 1 AND focus <= 10),
    confidence integer CHECK (confidence >= 1 AND confidence <= 10),
    notes text,
    created_at timestamp with time zone DEFAULT now()
);

-- Create rewards table
CREATE TABLE IF NOT EXISTS rewards (
    id serial PRIMARY KEY,
    name text NOT NULL,
    description text,
    cost integer NOT NULL,
    purchased boolean DEFAULT false,
    purchased_at timestamp with time zone,
    created_at timestamp with time zone DEFAULT now()
);

-- Create badges table
CREATE TABLE IF NOT EXISTS badges (
    id serial PRIMARY KEY,
    name text NOT NULL,
    description text,
    icon text,
    requirement text,
    earned boolean DEFAULT false,
    earned_at timestamp with time zone,
    created_at timestamp with time zone DEFAULT now()
);

-- Enable Row Level Security (RLS)
ALTER TABLE habits ENABLE ROW LEVEL SECURITY;
ALTER TABLE habit_logs ENABLE ROW LEVEL SECURITY;
ALTER TABLE pre_match_checks ENABLE ROW LEVEL SECURITY;
ALTER TABLE rewards ENABLE ROW LEVEL SECURITY;
ALTER TABLE badges ENABLE ROW LEVEL SECURITY;

-- Create policies for public access (adjust as needed)
CREATE POLICY "Enable all operations for habits" ON habits FOR ALL USING (true);
CREATE POLICY "Enable all operations for habit_logs" ON habit_logs FOR ALL USING (true);
CREATE POLICY "Enable all operations for pre_match_checks" ON pre_match_checks FOR ALL USING (true);
CREATE POLICY "Enable all operations for rewards" ON rewards FOR ALL USING (true);
CREATE POLICY "Enable all operations for badges" ON badges FOR ALL USING (true);

