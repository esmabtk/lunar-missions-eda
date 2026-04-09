#SECTION 1: MY SETUP
import pandas as pd
import matplotlib
matplotlib.use('agg')
import matplotlib.pyplot as plt
df = pd.read_csv('lunar_missions.csv')

#SECTION 2: First look
print('='*50)
print('FIRST LOOK')
print('='*50)
print(f'Rows: {df.shape[0]}, Columns: {df.shape[1]}')
print()
print('First 5 rows:')
print(df.head())
print()
print('Column names:')
print(df.columns.tolist())
print()
#section 3: Data inspection type, missing value, dups, summary and unique values and full info
print('='*50)
print('DATA TYPES')
print('='*50)
print(df.dtypes)
print()

print('='*50)
print('MISSING VALUES')
print('='*50)
missing = df.isnull().sum()
print(missing)
print(f'\nTotal missing cells: {missing.sum()}')
print()

print('='*50)
print('DUPLICATES')
print('='*50)
dupes = df.duplicated().sum()
print(f'Duplicate rows: {dupes}')
print()

print('='*50)
print('SUMMARY STATISTICS')
print('='*50)
print(df.describe())
print()

print('='*50)
print('UNIQUE VALUES PER COLUMN')
print('='*50)
for col in df.columns:
    print(f'{col:20s}  {df[col].nunique():4d} unique values')
print()

print('='*50)
print('FULL INFO')
print('='*50)
df.info()
print()

print('='*50)
print('STEP 8: FULL INFO')
print('='*50)
df.info()
print()
#Convert dates to datetime AKA numbers
df['launch_date'] = pd.to_datetime(df['launch_date'])
df['launch_year'] = df['launch_date'].dt.year
df['launch_month'] = df['launch_date'].dt.month
df['launch_day'] = df['launch_date'].dt.day
df['launch_day_of_week'] = df['launch_date'].dt.dayofweek
day_names = {0:'Monday', 1:'Tuesday', 2:'Wednesday', 3:'Thursday',
             4:'Friday', 5:'Saturday', 6:'Sunday'}
df['launch_day_name'] = df['launch_day_of_week'].map(day_names)

print(df[['mission_name', 'launch_date', 'launch_year', 'launch_month',
          'launch_day', 'launch_day_name']].head(10))
print()
# Merge USSR and Russia
df_original = df.copy()
df['country'] = df['country'].replace('USSR', 'Russia')
print('Before merge:')
print(df_original['country'].value_counts())
print()
print('After merge:')
print(df['country'].value_counts())
print()
#Clean Data sets
df.to_csv('lunar_missions_clean.csv', index=False)
print('Saved: lunar_missions_clean.csv')
print()
# COLORS (used by all charts below)
COUNTRY_COLORS = {
    'USA':         '#3498db',
    'USSR':        '#e74c3c',
    'China':       '#e67e22',
    'Japan':       '#e84393',
    'India':       '#1abc9c',
    'Europe':      '#9b59b6',
    'Israel':      '#f1c40f',
    'South Korea': '#2ecc71',
    'Russia':      '#c0392b',
}
#SECTION 3 EDA
#Chart 1 mission by country (horizontal barchar)
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

counts_before = df_original['country'].value_counts()
colors_left = [COUNTRY_COLORS[c] for c in counts_before.index]
bars1 = axes[0].barh(counts_before.index, counts_before.values,
                      color=colors_left, edgecolor='white')
axes[0].set_title('Before: USSR and Russia separate', fontsize=13)
axes[0].set_xlabel('Number of missions')
axes[0].invert_yaxis()
for bar in bars1:
    w = bar.get_width()
    axes[0].text(w + 0.5, bar.get_y() + bar.get_height()/2,
                 str(int(w)), va='center', fontsize=11, fontweight='bold')

counts_after = df['country'].value_counts()
colors_right = [COUNTRY_COLORS[c] for c in counts_after.index]
bars2 = axes[1].barh(counts_after.index, counts_after.values,
                      color=colors_right, edgecolor='white')
axes[1].set_title('After: Russia merged into USSR (57)', fontsize=13)
axes[1].set_xlabel('Number of missions')
axes[1].invert_yaxis()
for bar in bars2:
    w = bar.get_width()
    axes[1].text(w + 0.5, bar.get_y() + bar.get_height()/2,
                 str(int(w)), va='center', fontsize=11, fontweight='bold')

plt.suptitle('Lunar Missions by Country — Horizontal', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('chart_horizontal.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_horizontal.png')
# chart 2 Mission by country ( Vertical)
bars1 = axes[0].bar(counts_before.index, counts_before.values,
                     color=colors_left, edgecolor='white')
axes[0].set_title('Before: USSR and Russia separate', fontsize=13)
axes[0].set_ylabel('Number of missions')
axes[0].tick_params(axis='x', rotation=45)
for bar in bars1:
    h = bar.get_height()
    axes[0].text(bar.get_x() + bar.get_width()/2, h + 0.5,
                 str(int(h)), ha='center', fontsize=11, fontweight='bold')

bars2 = axes[1].bar(counts_after.index, counts_after.values,
                     color=colors_right, edgecolor='white')
axes[1].set_title('After: Russia merged into USSR (57)', fontsize=13)
axes[1].set_ylabel('Number of missions')
axes[1].tick_params(axis='x', rotation=45)
for bar in bars2:
    h = bar.get_height()
    axes[1].text(bar.get_x() + bar.get_width()/2, h + 0.5,
                 str(int(h)), ha='center', fontsize=11, fontweight='bold')

plt.suptitle('Lunar Missions by Country — Vertical', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('chart_vertical.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_vertical.png')
#chart 3 LAunch by day of the week 
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_counts = df['launch_day_name'].value_counts().reindex(day_order)

print('='*50)
print('LAUNCHES BY DAY OF WEEK')
print('='*50)
for day, count in day_counts.items():
    bar = '#' * int(count)
    print(f'{day:12s}  {count:3d}  {bar}')
print()

fig, ax = plt.subplots(figsize=(10, 5))
DAY_COLORS = {
    'Monday':    '#3498db',
    'Tuesday':   '#2ecc71',
    'Wednesday': '#e67e22',
    'Thursday':  '#9b59b6',
    'Friday':    '#e84393',
    'Saturday':  '#1abc9c',
    'Sunday':    '#e74c3c',
}
colors = [DAY_COLORS[d] for d in day_order]
bars = ax.bar(day_counts.index, day_counts.values, color=colors, edgecolor='white')
for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, h + 0.5,
            str(int(h)), ha='center', fontsize=12, fontweight='bold')
ax.set_title('Which day of the week were Moon missions launched?', fontsize=14)
ax.set_ylabel('Number of launches')
plt.tight_layout()
plt.savefig('chart_launches_by_weekday.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_launches_by_weekday.png')
#Chart 4 success vs failure
outcome_counts = df['outcome_category'].value_counts()

print('='*50)
print('SUCCESS vs FAILURE')
print('='*50)
for outcome, count in outcome_counts.items():
    print(f'{outcome:20s}  {count:3d}  ({count/len(df)*100:.1f}%)')
print()

fig, ax = plt.subplots(figsize=(8, 5))
OUTCOME_COLORS = {
    'Success':         '#2ecc71',
    'Failure':         '#e74c3c',
    'Partial Failure': '#f39c12',
}
outcome_order = ['Success', 'Failure', 'Partial Failure']
outcome_vals = [outcome_counts[o] for o in outcome_order]
colors = [OUTCOME_COLORS[o] for o in outcome_order]
bars = ax.bar(outcome_order, outcome_vals, color=colors, edgecolor='white', width=0.6)
for bar in bars:
    h = bar.get_height()
    pct = h / len(df) * 100
    ax.text(bar.get_x() + bar.get_width()/2, h + 0.5,
            f'{int(h)} ({pct:.1f}%)', ha='center', fontsize=12, fontweight='bold')
ax.set_title('Mission outcomes: success vs failure', fontsize=14)
ax.set_ylabel('Number of missions')
plt.tight_layout()
plt.savefig('chart_success_vs_failure.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_success_vs_failure.png')
# Success rate by country
countries = df['country'].unique()
results = []
for country in countries:
    country_df = df[df['country'] == country]
    total = len(country_df)
    successes = len(country_df[country_df['outcome_category'] == 'Success'])
    failures = total - successes
    rate = successes / total * 100
    results.append({
        'country': country,
        'total': total,
        'successes': successes,
        'failures': failures,
        'success_rate': round(rate, 1)
    })
results = sorted(results, key=lambda x: x['success_rate'], reverse=True)

print('='*50)
print('SUCCESS RATE PER COUNTRY')
print('='*50)
for r in results:
    bar = '#' * int(r['success_rate'] / 5)
    print(f"{r['country']:15s}  {r['successes']:2d}/{r['total']:2d}  = {r['success_rate']:5.1f}%  {bar}")
print()

fig, ax = plt.subplots(figsize=(12, 6))
country_names = [r['country'] for r in results]
success_vals = [r['successes'] for r in results]
failure_vals = [r['failures'] for r in results]
rate_vals = [r['success_rate'] for r in results]
bars_success = ax.bar(country_names, success_vals, color='#2ecc71',
                       edgecolor='white', label='Success')
bars_failure = ax.bar(country_names, failure_vals, bottom=success_vals,
                       color='#e74c3c', edgecolor='white', label='Failure')
for i, (name, rate, total) in enumerate(zip(country_names, rate_vals,
                                             [r['total'] for r in results])):
    ax.text(i, total + 0.5, f'{rate}%',
            ha='center', fontsize=11, fontweight='bold')
ax.set_title('Success rate per country (green=success, red=failure)', fontsize=14)
ax.set_ylabel('Number of missions')
ax.tick_params(axis='x', rotation=45)
ax.legend()
plt.tight_layout()
plt.savefig('chart_success_rate_by_country.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_success_rate_by_country.png')
# Pie charts
fig, axes = plt.subplots(2, 2, figsize=(16, 14))
#Pie 1 mission outcome
outcome_data = df['outcome_category'].value_counts()
outcome_colors = ['#2ecc71', '#e74c3c', '#f39c12']
axes[0, 0].pie(outcome_data.values, labels=outcome_data.index,
               autopct='%1.1f%%', colors=outcome_colors,
               startangle=90, textprops={'fontsize': 12},
               pctdistance=0.75)
axes[0, 0].set_title('Mission outcomes', fontsize=13, fontweight='bold')
# pie 2 mission type / cleaned chart as the previous overlaped
type_data = df['mission_type'].value_counts()
type_colors = ['#3498db', '#e74c3c', '#1abc9c', '#9b59b6',
               '#e67e22', '#e84393', '#2ecc71', '#f1c40f', '#c0392b']
wedges, texts, autotexts = axes[0, 1].pie(
    type_data.values, colors=type_colors,
    autopct='%1.1f%%', startangle=90,
    pctdistance=0.75, textprops={'fontsize': 9})

# Hide labels on the pie, use legend instead
for text in texts:
    text.set_text('')

# Hide percentages smaller than 5%
for i, autotext in enumerate(autotexts):
    pct = type_data.values[i] / type_data.values.sum() * 100
    if pct < 5:
        autotext.set_text('')

legend_labels = [f'{name} ({val})' for name, val in zip(type_data.index, type_data.values)]
axes[0, 1].legend(wedges, legend_labels, loc='center left',
                   bbox_to_anchor=(1, 0.5), fontsize=10)
axes[0, 1].set_title('Mission types', fontsize=13, fontweight='bold')
# pie 3 Crewed vs uncrewd 
crewed_data = df['crewed'].value_counts()
crewed_labels = [f'Uncrewed ({crewed_data["No"]})',
                 f'Crewed ({crewed_data["Yes"]})']
crewed_colors = ['#3498db', '#e74c3c']
axes[1, 0].pie(crewed_data.values, labels=crewed_labels,
               autopct='%1.1f%%', colors=crewed_colors,
               startangle=90, textprops={'fontsize': 12},
               pctdistance=0.75,
               explode=(0, 0.08))
axes[1, 0].set_title('Crewed vs uncrewed', fontsize=13, fontweight='bold')
# pie 4 country share
country_data = df['country'].value_counts()
country_colors = [COUNTRY_COLORS[c] for c in country_data.index]
wedges2, texts2, autotexts2 = axes[1, 1].pie(
    country_data.values, colors=country_colors,
    autopct='%1.1f%%', startangle=90,
    pctdistance=0.75, textprops={'fontsize': 9})

for text in texts2:
    text.set_text('')

for i, autotext in enumerate(autotexts2):
    pct = country_data.values[i] / country_data.values.sum() * 100
    if pct < 5:
        autotext.set_text('')

legend_labels2 = [f'{name} ({val})' for name, val in zip(country_data.index, country_data.values)]
axes[1, 1].legend(wedges2, legend_labels2, loc='center left',
                   bbox_to_anchor=(1, 0.5), fontsize=10)
axes[1, 1].set_title('Missions by country', fontsize=13, fontweight='bold')

plt.suptitle('Lunar Missions — Proportional Analysis', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('chart_pie_charts.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_pie_charts.png')
#Section 4 Time analysis

# First successful mission for each type
# First successful mission for each type
print('='*50)
print('FIRSTS - Key milestones')
print('='*50)
milestones = [
    ('Impactor', 'First to reach Moon'),
    ('Flyby', 'First flyby'),
    ('Orbiter', 'First orbit'),
    ('Lander', 'First soft landing'),
    ('Rover', 'First rover'),
    ('Sample Return', 'First sample return'),
    ('Crewed Orbiter', 'First crewed orbit'),
    ('Crewed Landing', 'First crewed landing'),
]
milestone_rows = []
for mission_type, label in milestones:
    first = df[(df['mission_type'] == mission_type) &
               (df['outcome_category'] == 'Success')]
    if len(first) > 0:
        first = first.iloc[0]
        milestone_rows.append({
            'Milestone': label,
            'Mission': first['mission_name'],
            'Year': first['year'],
            'Country': first['country']
        })

# ADD THIS BLOCK — notable missions
notable = [
    ('First Indian landing', 'Chandrayaan-3'),
    ('First far side landing', "Chang'e 4"),
    ('First far side sample return', "Chang'e 6"),
    ('First private soft landing', 'IM-1'),
    ('First crewed flyby since Apollo', 'Artemis II'),
    ('First Japanese soft landing', 'SLIM'),
]

for label, name in notable:
    match = df[df['mission_name'] == name]
    if len(match) > 0:
        row = match.iloc[0]
        milestone_rows.append({
            'Milestone': label,
            'Mission': row['mission_name'],
            'Year': row['year'],
            'Country': row['country']
        })

milestone_rows = sorted(milestone_rows, key=lambda x: x['Year'])
# END OF NEW BLOCK

if len(milestone_rows) > 0:
    milestone_table = pd.DataFrame(milestone_rows)
    print(milestone_table.to_string(index=False))
    print()
    fig, ax = plt.subplots(figsize=(14, 7))
    colors = [COUNTRY_COLORS.get(c, '#888888') for c in milestone_table['Country']]
    ax.scatter(milestone_table['Year'], range(len(milestone_table)), c=colors, s=200, zorder=5, edgecolors='white', linewidth=2)
    for i, row in milestone_table.iterrows():
        idx = list(milestone_table.index).index(i)
        ax.text(row['Year'] + 0.5, idx, f"  {row['Milestone']} — {row['Mission']} ({row['Country']})", va='center', fontsize=10)
    ax.set_yticks([])
    ax.set_xlabel('Year')
    ax.set_title('Key milestones in lunar exploration', fontsize=14, fontweight='bold')
    ax.grid(axis='x', alpha=0.3)
    ax.set_xlim(1955, 2035)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    plt.tight_layout()
    plt.savefig('chart_milestones.png', dpi=150, bbox_inches='tight')
    plt.show()
    print('Saved: chart_milestones.png')
else:
    print('No milestones found')
    print(df['mission_type'].unique())

# Biggest gaps between missions
print('='*50)
print('BIGGEST GAPS BETWEEN MISSIONS')
print('='*50)

# Biggest gaps between missions
print('='*50)
print('BIGGEST GAPS BETWEEN MISSIONS')
print('='*50)
df_sorted = df.sort_values('launch_date')
df_sorted['gap_days'] = df_sorted['launch_date'].diff().dt.days
df_sorted['gap_years'] = (df_sorted['gap_days'] / 365.25).round(1)
top_gaps = df_sorted.nlargest(10, 'gap_days')[['mission_name', 'year', 'country',
                                                 'gap_days', 'gap_years']].copy()
top_gaps.columns = ['Mission', 'Year', 'Country', 'Gap (days)', 'Gap (years)']

labels = []
for i in range(len(top_gaps)):
    if i == 0:
        labels.append('Max gap')
    elif i == len(top_gaps) - 1:
        labels.append('Min gap')
    else:
        labels.append(f'Gap {i}')
top_gaps['Label'] = labels
print(top_gaps.to_string(index=False))
print()

# Chart 1: Top 10 gaps
fig, ax = plt.subplots(figsize=(12, 5))
bar_colors = []
for i in range(len(top_gaps)):
    if i == 0:
        bar_colors.append('#e74c3c')
    elif i == len(top_gaps) - 1:
        bar_colors.append('#3498db')
    else:
        bar_colors.append('#f39c12')

bar_labels = top_gaps['Label'] + ' (' + top_gaps['Gap (years)'].astype(str) + ' yrs)'
bars = ax.barh(bar_labels, top_gaps['Gap (years)'].values,
               color=bar_colors, edgecolor='white')
for bar in bars:
    w = bar.get_width()
    ax.text(w + 0.1, bar.get_y() + bar.get_height()/2,
            f'{w:.1f} yrs', va='center', fontsize=10, fontweight='bold')
ax.set_title('Longest gaps between lunar missions', fontsize=14, fontweight='bold')
ax.set_xlabel('Gap (years)')
ax.invert_yaxis()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig('chart_gaps.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_gaps.png')

# Chart 2: The two great pauses (all missions vs crewed)
print('='*50)
print('THE TWO GREAT PAUSES')
print('='*50)

gap_any_years = round(df_sorted['gap_days'].max() / 365.25, 1)

crewed_df = df[df['crewed'] == 'Yes'].sort_values('launch_date')
crewed_df['gap_days'] = crewed_df['launch_date'].diff().dt.days
max_crewed = crewed_df.nlargest(1, 'gap_days').iloc[0]
gap_crewed_years = round(max_crewed['gap_days'] / 365.25, 1)

print(f"Longest gap between ANY missions:    {gap_any_years} years (1978-1990)")
print(f"Longest gap between CREWED missions: {gap_crewed_years} years (1972-2026)")
print()

fig, ax = plt.subplots(figsize=(10, 4))
labels = ['Between any missions\n(1978-1990)',
          'Between crewed missions\n(1972-2026)']
values = [gap_any_years, gap_crewed_years]
colors = ['#f39c12', '#e74c3c']
bars = ax.barh(labels, values, color=colors, edgecolor='white', height=0.5)
for bar in bars:
    w = bar.get_width()
    ax.text(w + 0.5, bar.get_y() + bar.get_height()/2,
            f'{w} years', va='center', fontsize=13, fontweight='bold')
ax.set_title('The two great pauses in lunar exploration', fontsize=14, fontweight='bold')
ax.set_xlabel('Years')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig('chart_great_pauses.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_great_pauses.png')

# Busiest years
print('='*50)
print('BUSIEST YEARS')
print('='*50)

year_counts = df.groupby('year').size().reset_index(name='Missions')
year_counts = year_counts.sort_values('Missions', ascending=False)
top_years = year_counts.head(10)
print(top_years.to_string(index=False))
print()
# chart top 10 busiest years
fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(top_years['year'].astype(str), top_years['Missions'],
              color='#3498db', edgecolor='white')
for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, h + 0.2,
            str(int(h)), ha='center', fontsize=12, fontweight='bold')
ax.set_title('Top 10 busiest years for lunar missions', fontsize=14, fontweight='bold')
ax.set_ylabel('Number of missions')
ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.savefig('chart_busiest_years.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_busiest_years.png')
# Worst years for failures
print('='*50)
print('WORST YEARS (most failures)')
print('='*50)

failures = df[df['outcome_category'] == 'Failure']
fail_by_year = failures.groupby('year').size().reset_index(name='Failures')
fail_by_year = fail_by_year.sort_values('Failures', ascending=False).head(10)
print(fail_by_year.to_string(index=False))
print()
#Chart Worst years
fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(fail_by_year['year'].astype(str), fail_by_year['Failures'],
              color='#e74c3c', edgecolor='white')
for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, h + 0.1,
            str(int(h)), ha='center', fontsize=12, fontweight='bold')
ax.set_title('Years with most mission failures', fontsize=14, fontweight='bold')
ax.set_ylabel('Number of failures')
ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.savefig('chart_worst_years.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_worst_years.png')
# Each country's first and last mission
print('='*50)
print('EACH COUNTRY: FIRST AND LAST MISSION')
print('='*50)

country_timeline = []
for country in df['country'].value_counts().index:
    country_df = df[df['country'] == country].sort_values('launch_date')
    first = country_df.iloc[0]
    last = country_df.iloc[-1]
    total = len(country_df)
    successes = len(country_df[country_df['outcome_category'] == 'Success'])
    country_timeline.append({
        'Country': country,
        'Missions': total,
        'First mission': first['mission_name'],
        'First year': first['year'],
        'Last mission': last['mission_name'],
        'Last year': last['year'],
        'Success rate': f"{successes/total*100:.0f}%"
    })

timeline_table = pd.DataFrame(country_timeline)
print(timeline_table.to_string(index=False))
print()

# Chart: country timelines

fig, ax = plt.subplots(figsize=(14, 5))

# Sort by first year (earliest at top)
timeline_table = timeline_table.sort_values('First year')

for i, row in timeline_table.iterrows():
    idx = list(timeline_table.index).index(i)
    color = COUNTRY_COLORS.get(row['Country'], '#888888')
    first = row['First year']
    last = row['Last year']
    
    # Draw line from first to last year
    ax.plot([first, last], [idx, idx],
            color=color, linewidth=6, solid_capstyle='round')
    ax.scatter([first, last], [idx, idx],
               color=color, s=100, zorder=5, edgecolors='white', linewidth=2)
    
    # Label on the left
    ax.text(first - 1, idx,
            f"{row['Country']}  ",
            va='center', ha='right', fontsize=11, fontweight='bold')
    
    # Label on the right
    ax.text(last + 1, idx,
            f"{row['Missions']} missions, {row['Success rate']}",
            va='center', ha='left', fontsize=10)

ax.set_yticks([])
ax.set_xlabel('Year')
ax.set_title('When did each country explore the Moon?', fontsize=14, fontweight='bold')
ax.set_xlim(1950, 2035)
ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('chart_country_timelines.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_country_timelines.png')
# Crewed vs uncrewed success rate
print('='*50)
print('CREWED VS UNCREWED SUCCESS RATE')
print('='*50)

crew_rows = []
for crew_status in ['Yes', 'No']:
    subset = df[df['crewed'] == crew_status]
    total = len(subset)
    successes = len(subset[subset['outcome_category'] == 'Success'])
    failures = total - successes
    rate = successes / total * 100
    label = 'Crewed' if crew_status == 'Yes' else 'Uncrewed'
    crew_rows.append({
        'Type': label,
        'Total': total,
        'Success': successes,
        'Failure': failures,
        'Success rate': f"{rate:.1f}%"
    })

crew_table = pd.DataFrame(crew_rows)
print(crew_table.to_string(index=False))
print()

# Chart: crewed vs uncrewed stacked
fig, ax = plt.subplots(figsize=(8, 5))
types = [r['Type'] for r in crew_rows]
success_vals = [r['Success'] for r in crew_rows]
failure_vals = [r['Failure'] for r in crew_rows]

bars_s = ax.bar(types, success_vals, color='#2ecc71',
                edgecolor='white', label='Success', width=0.5)
bars_f = ax.bar(types, failure_vals, bottom=success_vals,
                color='#e74c3c', edgecolor='white', label='Failure', width=0.5)

for i, row in enumerate(crew_rows):
    ax.text(i, row['Total'] + 0.5, row['Success rate'],
            ha='center', fontsize=13, fontweight='bold')

ax.set_title('Crewed vs uncrewed: success rate comparison', fontsize=14, fontweight='bold')
ax.set_ylabel('Number of missions')
ax.legend()
plt.tight_layout()
plt.savefig('chart_crewed_vs_uncrewed.png', dpi=150, bbox_inches='tight')
plt.show()
print('Saved: chart_crewed_vs_uncrewed.png')

print()
print('='*50)
print('EDA COMPLETE!')
print('='*50)
print(f'Total charts saved: 5')
print(f'Clean data saved: lunar_missions_clean.csv')