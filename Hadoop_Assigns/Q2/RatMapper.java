public void map(LongWritable key, Text value, Context context) throws IOException, InterruptedException {
    String[] parts = value.toString().split(",");
    if (parts.length >= 3) {
        context.write(new Text(parts[0]), new IntWritable(Integer.parseInt(parts[2])));
    }
}