SELECT 
    *
  from {{ source('paysim', 'raw_transactions') }}
  where is_fraud is true