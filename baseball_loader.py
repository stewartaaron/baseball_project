import pandas as pd
from sqlalchemy import create_engine, text, String, Float
import logging
import sys

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
stream_handler = logging.StreamHandler(sys.stdout)
logger.addHandler(stream_handler)

df = pd.read_csv('mlb-player-stats-Batters.csv')
if df.empty:
    logger.error("DataFrame is empty. Exiting.")
    sys.exit(1)
rename_columns = {
    'Player': 'player',
    'Team': 'team',
    'Pos': 'position',
    'Age': 'age',
    'G': 'games_played',
    'AB': 'at_bat',
    'R': 'runs',
    'H': 'hit',
    '2B': 'double',
    '3B': 'triple',
    'HR': 'home_run',
    'RBI': 'rbi',
    'SB': 'stolen_base',
    'CS': 'caught_steal',
    'BB': 'walk',
    'SO': 'strike_out',
    'SH': 'sac_hit',
    'SF': 'sac_fly',
    'HBP': 'hit_by_pitch',
    'BA': 'bat_avg',
    'OBP': 'on_base_perc',
    'SLG': 'slugging_perc',
    'OPS': 'on_base_plus_slugging'
}

df.rename(columns=rename_columns, inplace=True)
teams = df['team'].unique()
engine = create_engine('postgresql://postgres:12345@localhost:5432/baseball')
if engine is None:
    logger.error("Could not connect to postgres database. Exiting.")
    sys.exit(1)
else:
    logger.info("Connected to postgres database successfully.")

def team_create(teams):
    dtype = {
        'player': String(50),
        'team': String(100),
        'position': String(10),
        'age': Float,
        'games_played': Float,
        'at_bat': Float,
        'runs': Float,
        'hit': Float,
        'double': Float,
        'triple': Float,
        'home_run': Float,
        'rbi': Float,
        'stolen_base': Float,
        'caught_steal': Float,
        'walk': Float,
        'strike_out': Float,
        'sac_hit': Float,
        'sac_fly': Float,
        'hit_by_pitch': Float,
        'bat_avg': Float,
        'on_base_perc': Float,
        'slugging_perc': Float,
        'on_base_plus_slugging': Float
    }
    for team in teams:
        team_df = df[df['team'] == team]
        logger.info(f"Processing team: {team} with {len(team_df)} records.")
        table_name = team.replace(' ', '_')
        team_df.to_sql(table_name, engine, if_exists='replace', index=False, dtype=dtype)


team_create(teams)