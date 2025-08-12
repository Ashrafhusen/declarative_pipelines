# import dlt 

# @dlt.table(
#     name = 'streaming_table'
# )

# def streaming_table():
#     df = spark.readStream.table("dltashraf.source.orders")
#     return df

# @dlt.table(
#     name = "mat_view"
# )

# def mat_view():
#     df = spark.read.table("streaming_table")
#     return df


# @dlt.view(
#     name='batch_view'
# )
# def batch_view():
#     df = spark.read.table("dltashraf.source.orders")
#     return df


# @dlt.view(
#     name = 'first_stream_table'
# )

# def first_stream_view():
#     df = spark.readStream.table("dltashraf.source.orders")
#     return df 




