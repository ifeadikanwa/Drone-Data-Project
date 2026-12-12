from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    from_json, col, avg, window, timestamp_seconds
)
from pyspark.sql.types import (
    StructType, StructField, DoubleType
)

spark = (
    SparkSession.builder
    .appName("DroneTelemetry")
    .master("local[2]")
    .config("spark.sql.shuffle.partitions", "2")
    .config("spark.sql.session.timeZone", "UTC")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("WARN")

schema = StructType([
    StructField("timestamp", DoubleType()),
    StructField("height", DoubleType()),
    StructField("pitch", DoubleType()),
    StructField("roll", DoubleType()),
    StructField("yaw", DoubleType()),
    StructField("battery", DoubleType())
])

raw_df = (
    spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", "localhost:9092")
    .option("subscribe", "drone_telemetry")
    .option("startingOffsets", "latest")
    .load()
)

telemetry_df = (
    raw_df
    .select(
        from_json(
            col("value").cast("string"), schema
        ).alias("data")
    )
    .select("data.*")
    .withColumn(
        "event_time",
        timestamp_seconds(col("timestamp"))
    )
)

agg_df = (
    telemetry_df
    .groupBy(window(col("event_time"), "10 seconds"))
    .agg(
        avg("height").alias("avg_height"),
        avg("battery").alias("avg_battery"),
        avg("pitch").alias("avg_pitch"),
        avg("roll").alias("avg_roll"),
        avg("yaw").alias("avg_yaw")
    )
    .select(
        col("window.start").alias("start_time"),
        col("window.end").alias("end_time"),
        "avg_height",
        "avg_battery",
        "avg_pitch",
        "avg_roll",
        "avg_yaw"
    )
)

def save_batch(batch_df, batch_id):
    batch_df.orderBy("start_time").show(truncate=False)

    (
        batch_df.coalesce(1)
        .write
        .mode("overwrite")
        .option("header", "true")
        .csv("aggregated_telemetry")
    )

    print(f"Batch {batch_id} saved successfully.")

query = (
    agg_df.writeStream
    .outputMode("complete")
    .foreachBatch(save_batch)
    .option("checkpointLocation", "checkpoint_dir")
    .trigger(processingTime="5 seconds")
    .start()
)

print("Spark is listening for drone telemetry...")

query.awaitTermination()