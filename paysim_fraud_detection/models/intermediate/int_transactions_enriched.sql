WITH base AS (
    SELECT * FROM {{ ref('stg_transactions') }}
)

SELECT
    *,

    -- flag transactions above 200k as high value
    amount > 200000 AS is_high_value,

    -- sender's balance should drop by exactly the transaction amount;
    -- when it doesn't, money left the account without the balance reflecting it — strong fraud signal
    ("oldbalanceOrg" - amount) <> "newbalanceOrig" AS is_balance_mismatch

FROM base
