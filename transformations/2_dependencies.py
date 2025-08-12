# import dlt
# from pyspark.sql.functions import *


# @dlt.table(
#     name = "staging_orders"
# )

# def staging_orders():
#     df = spark.readStream.table("dltashraf.source.orders")
#     return df


# @dlt.view(
#     name = 'orders_transform'
# )

# def orders_transform():
#     df = spark.readStream.table("staging_orders")
#     df = df.withColumn("order_status", lower(col('order_status')))
#     return df  

# @dlt.table(
#     name = 'aggregated_orders'
# )

# def aggregated_orders():
#     df = spark.readStream.table("orders_transform")
#     df = df.groupBy("order_status").count()
#     return df



