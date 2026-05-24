import unittest

from demographic_data_analyzer import calculate_demographic_data


class TestDemographicDataAnalyzer(unittest.TestCase):
    def test_calculate_demographic_data_returns_expected_metrics(self):
        result = calculate_demographic_data(print_data=False)

        self.assertEqual(set(result.keys()), {
            'race_count',
            'average_age_men',
            'percentage_bachelors',
            'higher_education_rich',
            'lower_education_rich',
            'min_work_hours',
            'rich_percentage',
            'highest_earning_country',
            'highest_earning_country_percentage',
            'top_IN_occupation'
        })
        self.assertIsInstance(result['average_age_men'], float)
        self.assertIsInstance(result['percentage_bachelors'], float)
        self.assertIsInstance(result['higher_education_rich'], float)
        self.assertIsInstance(result['lower_education_rich'], float)
        self.assertIsInstance(result['rich_percentage'], float)
        self.assertIsInstance(result['highest_earning_country_percentage'], float)


if __name__ == '__main__':
    unittest.main()
