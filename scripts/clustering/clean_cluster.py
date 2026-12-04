import pandas as pd

df = pd.read_csv("tmscore_results/pocket_grouping_strict.csv",index_col=False)

df['pdb_id'] = df['pocket_name'].apply(lambda x: x.split('_')[0].upper())
df['is_smrt'] = df['pocket_name'].apply(lambda x: 'pocket_pocket' in x)

smrt_groups = df[df['is_smrt']]['group_index'].unique()

df = df[['pdb_id','group_index']].drop_duplicates()

df = df[~df['group_index'].isin(smrt_groups)]
df = df.sort_values(by=['group_index']).reset_index(drop=True)
df.to_csv("tmscore_results/pocket_grouping_strict_no_smrt.csv",index=False)

