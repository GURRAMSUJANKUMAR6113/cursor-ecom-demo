WITH MonthlySales AS (
    SELECT
        STRFTIME('%Y-%m', o.order_date) AS sales_month,
        p.category,
        p.product_id,
        p.name AS product_name,
        SUM(oi.quantity) AS units_sold,
        SUM(oi.quantity * oi.price) AS revenue
    FROM
        orders o
    JOIN
        order_items oi ON o.order_id = oi.order_id
    JOIN
        products p ON oi.product_id = p.product_id
    WHERE
        o.order_date >= STRFTIME('%Y-%m-%d %H:%M:%S', DATE('now', '-12 months'))
    GROUP BY
        sales_month, p.category, p.product_id, p.name
),
CategoryMonthlyAgg AS (
    SELECT
        sales_month,
        category,
        SUM(revenue) AS total_monthly_revenue,
        SUM(units_sold) AS total_monthly_units_sold
    FROM
        MonthlySales
    GROUP BY
        sales_month, category
),
TopProductsPerCategory AS (
    SELECT
        category,
        product_id,
        product_name,
        SUM(revenue) AS product_total_revenue,
        ROW_NUMBER() OVER(PARTITION BY category ORDER BY SUM(revenue) DESC) as rn
    FROM
        MonthlySales
    GROUP BY
        category, product_id, product_name
)
SELECT
    cma.category,
    SUM(cma.total_monthly_revenue) AS total_revenue,
    SUM(cma.total_monthly_units_sold) AS total_units_sold,
    SUM(cma.total_monthly_revenue) * 1.0 / SUM(cma.total_monthly_units_sold) AS avg_price,
    MAX(CASE WHEN tpc.rn = 1 THEN tpc.product_id END) AS top_selling_product_id,
    MAX(CASE WHEN tpc.rn = 1 THEN tpc.product_name END) AS top_selling_product_name
FROM
    CategoryMonthlyAgg cma
LEFT JOIN
    TopProductsPerCategory tpc ON cma.category = tpc.category
GROUP BY
    cma.category
ORDER BY
    total_revenue DESC;


