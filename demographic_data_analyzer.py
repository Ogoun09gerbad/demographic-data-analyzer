import pandas as pd


def calculate_demographic_data(print_data=True):
    df = pd.read_csv("adult.data.csv", skipinitialspace=True)
    df.columns = df.columns.str.strip()

    if print_data:
        print(df.columns)

    income_col = 'income' if 'income' in df.columns else 'salary'
    hours_col = 'hours.per.week' if 'hours.per.week' in df.columns else 'hours-per-week'
    country_col = 'native.country' if 'native.country' in df.columns else 'native-country'

    race_count = df['race'].value_counts()

    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    total = len(df)
    percentage_bachelors = round(len(df[df['education'] == 'Bachelors']) / total * 100, 1)

    higher_education = df[df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
    higher_education_rich = round(
        len(higher_education[higher_education[income_col] == '>50K']) / len(higher_education) * 100,
        1
    )

    lower_education = df[~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
    lower_education_rich = round(
        len(lower_education[lower_education[income_col] == '>50K']) / len(lower_education) * 100,
        1
    )

    min_work_hours = df[hours_col].min()

    min_workers = df[df[hours_col] == min_work_hours]
    rich_percentage = round(
        len(min_workers[min_workers[income_col] == '>50K']) / len(min_workers) * 100,
        1
    )

    country_wealth = df[df[income_col] == '>50K'][country_col].value_counts()
    country_total = df[country_col].value_counts()

    rich_percentage_country = (country_wealth / country_total * 100).dropna()

    highest_earning_country = rich_percentage_country.idxmax()
    highest_earning_country_percentage = round(rich_percentage_country.max(), 1)

    india_rich = df[(df[country_col] == 'India') & (df[income_col] == '>50K')]
    top_IN_occupation = india_rich['occupation'].value_counts().idxmax()

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }