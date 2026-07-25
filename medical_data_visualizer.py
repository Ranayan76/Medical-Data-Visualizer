import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# impori the csv file

df = pd.read_csv('medical_examination.csv')

# 2 overweight calculater
df['overweight'] =(df['weight'] / (df['height'] / 100) ** 2 > 25).astype(int)
print(df['overweight'].head())
# 3
df['cholesterol'] = (df['cholesterol']>1).astype(int)
df['gluc'] = (df['gluc'] > 1). astype(int)
print(df[['cholesterol', 'gluc']].head())
# 4 clening the data by removeing the wired values
df_heat = df[
    (df['ap_lo'] <= df['ap_hi']) &
    (df['height'] >= df['height'].quantile(0.025)) &
    (df['height'] <= df['height'].quantile(0.975)) &
    (df['weight'] >= df['weight'].quantile(0.025)) &
    (df['weight'] <= df['weight'].quantile(0.975))
]
print(df_heat.shape)
print(df.shape)

#5
def draw_cat_plot():
    df_cat = pd.melt(df, id_vars=['cardio'], value_vars=['cholesterol', 'gluc', 'alco', 'active', 'smoke', 'overweight'])
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')
    print(df_cat)

    fig = sns.catplot(x='variable', y='total', hue='value', col='cardio', kind='bar', data=df_cat).fig

    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # 12
    corr =  df_heat.corr()

    # 13
    mask = np.triu(corr)
    print(corr.head())



   # 14
    fig, ax = plt.subplots(figsize=(12, 12))
    sns.heatmap(corr, mask=mask, annot=True, fmt='.1f', square=True, ax=ax)

    # 15
    fig.savefig('heatmap.png')
    return fig


    # 16
    fig.savefig('heatmap.png')
    return fig
