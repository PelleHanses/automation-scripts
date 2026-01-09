# tables_config.py
# Example for JItsi metrics

TABLES = {
    "event_muc_joined": {
        "columns": [
            ("time", "TIMESTAMPTZ"),
            ("affiliation", "TEXT"),
            ("component", "TEXT"),
            ("env", "TEXT"),
            ("host", "TEXT"),
            ("is_breakout", "BOOLEAN"),
            ("joined_at", "BIGINT"),
            ("namespace", "TEXT"),
            ("room_jid", "TEXT"),
            ("room_name", "TEXT"),
            ("room_prefix", "TEXT"),
            ("service", "TEXT"),
            ("tenant", "TEXT"),
            ("user_id", "TEXT"),
            ("user_org", "TEXT")
        ],
        "unique": ["time", "room_jid"]
    },
    "event_muc_left": {
        "columns": [
            ("time", "TIMESTAMPTZ"),
            ("affiliation", "TEXT"),
            ("component", "TEXT"),
            ("env", "TEXT"),
            ("host", "TEXT"),
            ("is_breakout", "BOOLEAN"),
            ("joined_at", "BIGINT"),
            ("left_at", "BIGINT"),
            ("namespace", "TEXT"),
            ("room_jid", "TEXT"),
            ("room_name", "TEXT"),
            ("room_prefix", "TEXT"),
            ("service", "TEXT"),
            ("tenant", "TEXT"),
            ("user_id", "TEXT"),
            ("user_org", "TEXT")
        ],
        "unique": ["time", "room_jid"]
    },
    "event_muc_created": {
        "columns": [
            ("time", "TIMESTAMPTZ"),
            ("component", "TEXT"),
            ("created_at", "BIGINT"),
            ("env", "TEXT"),
            ("host", "TEXT"),
            ("is_breakout", "BOOLEAN"),
            ("namespace", "TEXT"),
            ("room_jid", "TEXT"),
            ("room_name", "TEXT"),
            ("room_prefix", "TEXT"),
            ("service", "TEXT"),
            ("tenant", "TEXT")
        ],
        "unique": ["time", "room_jid"]
    },
    "event_muc_destroyed": {
        "columns": [
            ("time", "TIMESTAMPTZ"),
            ("component", "TEXT"),
            ("created_at", "BIGINT"),
            ("destroyed_at", "BIGINT"),
            ("env", "TEXT"),
            ("host", "TEXT"),
            ("is_breakout", "BOOLEAN"),
            ("namespace", "TEXT"),
            ("room_jid", "TEXT"),
            ("room_name", "TEXT"),
            ("room_prefix", "TEXT"),
            ("service", "TEXT"),
            ("tenant", "TEXT")
        ],
        "unique": ["time", "room_jid"]
    }
}
