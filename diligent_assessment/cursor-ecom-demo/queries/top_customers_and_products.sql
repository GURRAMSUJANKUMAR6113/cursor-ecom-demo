WITH CustomerRevenue AS (
    SELECT
        c.customer_id,
        c.name,
        c.email,
        SUM(oi.quantity * oi.price) AS total_revenue,
        COUNT(DISTINCT o.order_id) AS total_orders,
        SUM(oi.quantity * oi.price) / COUNT(DISTINCT o.order_id) AS avg_order_value
    FROM
        customers c
    JOIN
        orders o ON c.customer_id = o.customer_id
    JOIN
        order_items oi ON o.order_id = oi.order_id
    GROUP BY
        c.customer_id, c.name, c.email
    ORDER BY
        total_revenue DESC
    LIMIT 10
),
CustomerProductRevenue AS (
    SELECT
        c.customer_id,
        p.product_id,
        p.name AS product_name,
        p.category,
        SUM(oi.quantity * oi.price) AS product_revenue
    FROM
        customers c
    JOIN
        orders o ON c.customer_id = o.customer_id
    JOIN
        order_items oi ON o.order_id = oi.order_id
    JOIN
        products p ON oi.product_id = p.product_id
    WHERE
        c.customer_id IN (SELECT customer_id FROM CustomerRevenue)
    GROUP BY
        c.customer_id, p.product_id, p.name, p.category
),
RankedCustomerProductRevenue AS (
    SELECT
        *,
        ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY product_revenue DESC) as rn
    FROM
        CustomerProductRevenue
)
SELECT
    cr.customer_id,
    cr.name,
    cr.email,
    cr.total_revenue,
    cr.total_orders,
    cr.avg_order_value,
    json_group_array(
        json_object(
            'product_id', rcpr.product_id,
            'name', rcpr.product_name,
            'category', rcpr.category,
            'revenue', rcpr.product_revenue
        )
    ) FILTER (WHERE rcpr.rn <= 3) AS top_products
FROM
    CustomerRevenue cr
LEFT JOIN
    RankedCustomerProductRevenue rcpr ON cr.customer_id = rcpr.customer_id
GROUP BY
    cr.customer_id, cr.name, cr.email, cr.total_revenue, cr.total_orders, cr.avg_order_value
ORDER BY
    cr.total_revenue DESC;


