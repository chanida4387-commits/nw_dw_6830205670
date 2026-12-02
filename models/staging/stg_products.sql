with source as (
    select * from {{ source('raw', 'products') }}
),

renamed as (
    select
        id as product_id,
        product_code,
        product_name,
        description,
        cast(split_part(cast(supplier_ids as varchar), ';', 1) as integer) as supplier_id,
        standard_cost,
        list_price,
        reorder_level,
        target_level,
        quantity_per_unit,
        cast(discontinued as boolean) as discontinued,
        minimum_reorder_quantity,
        case
            when trim(category) = 'Dairy \dl_northwind\.\products' then 'Dairy products'
            else category
        end as category,
        attachments
    from source
)

select * from renamed