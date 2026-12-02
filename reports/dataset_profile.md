# Dataset profiling report

- File: `data/samples/sample_customers_kaggle_schema.csv (LOCAL STAND-IN, not Kaggle data)`
- Rows profiled: **5,001**
- Columns: **32**
- Duplicate customer IDs: **1**

## Columns

| Column | dtype | Nulls | Null % | Mapping |
|---|---|---|---|---|
| customer_id | str | 1 | 0.02% | customer_id |
| signup_date | str | 0 | 0.00% | DROPPED (protected/unused) |
| age | int64 | 0 | 0.00% | DROPPED (protected/unused) |
| gender | str | 0 | 0.00% | DROPPED (protected/unused) |
| annual_income | float64 | 0 | 0.00% | DROPPED (protected/unused) |
| education | str | 0 | 0.00% | DROPPED (protected/unused) |
| marital_status | str | 0 | 0.00% | DROPPED (protected/unused) |
| dependents | int64 | 0 | 0.00% | DROPPED (protected/unused) |
| tenure | int64 | 0 | 0.00% | tenure_months |
| contract | str | 0 | 0.00% | contract_type |
| payment_method | str | 0 | 0.00% | payment_method |
| paperless_billing | str | 0 | 0.00% | paperless_billing |
| senior_citizen | int64 | 0 | 0.00% | DROPPED (protected/unused) |
| monthlycharges | str | 0 | 0.00% | monthly_charges |
| totalcharges | float64 | 1 | 0.02% | total_charges |
| num_services | int64 | 0 | 0.00% | num_services |
| has_phone_service | int64 | 0 | 0.00% | unmapped |
| has_internet_service | int64 | 0 | 0.00% | unmapped |
| has_online_security | int64 | 0 | 0.00% | unmapped |
| has_online_backup | int64 | 0 | 0.00% | unmapped |
| has_device_protection | int64 | 0 | 0.00% | unmapped |
| has_tech_support | int64 | 0 | 0.00% | unmapped |
| has_streaming_tv | int64 | 0 | 0.00% | unmapped |
| has_streaming_movies | int64 | 0 | 0.00% | unmapped |
| customer_satisfaction | float64 | 0 | 0.00% | customer_satisfaction |
| num_complaints | float64 | 0 | 0.00% | num_complaints |
| num_service_calls | int64 | 0 | 0.00% | customer_service_calls |
| late_payments | int64 | 0 | 0.00% | late_payments |
| avg_monthly_gb | float64 | 0 | 0.00% | avg_monthly_gb |
| days_since_last_interaction | int64 | 0 | 0.00% | days_since_last_interaction |
| credit_score | float64 | 247 | 4.94% | DROPPED (protected/unused) |
| churn | int64 | 0 | 0.00% | churn_status |

## Numeric columns

| Column | Min | Max | Mean |
|---|---|---|---|
| age | 18.0 | 79.0 | 48.3975 |
| annual_income | 7542.46 | 111849.27 | 59990.7852 |
| dependents | 0.0 | 3.0 | 1.4989 |
| tenure | -5.0 | 72.0 | 36.3587 |
| senior_citizen | 0.0 | 1.0 | 0.1636 |
| totalcharges | 21.23 | 8912.47 | 2552.9874 |
| num_services | 1.0 | 7.0 | 4.0234 |
| has_phone_service | 0.0 | 1.0 | 0.4983 |
| has_internet_service | 0.0 | 1.0 | 0.5005 |
| has_online_security | 0.0 | 1.0 | 0.4927 |
| has_online_backup | 0.0 | 1.0 | 0.5061 |
| has_device_protection | 0.0 | 1.0 | 0.4845 |
| has_tech_support | 0.0 | 1.0 | 0.5035 |
| has_streaming_tv | 0.0 | 1.0 | 0.4975 |
| has_streaming_movies | 0.0 | 1.0 | 0.4985 |
| customer_satisfaction | 1.0 | 10.0 | 5.5361 |
| num_complaints | 0.0 | 5.0 | 0.2993 |
| num_service_calls | 0.0 | 6.0 | 1.1862 |
| late_payments | 0.0 | 6.0 | 0.6111 |
| avg_monthly_gb | 0.37 | 323.67 | 59.3654 |
| days_since_last_interaction | 0.0 | 239.0 | 45.6807 |
| credit_score | 300.0 | 849.0 | 576.1759 |
| churn | 0.0 | 1.0 | 0.1448 |

## Categorical values (top values)

