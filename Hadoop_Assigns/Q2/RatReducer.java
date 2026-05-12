public void reduce(Text key, Iterable<IntWritable> values, Context context) throws IOException, InterruptedException {
    int sum = 0, count = 0;
    for (IntWritable val : values) {
        sum += val.get();
        count++;
    }
    context.write(key, new FloatWritable((float) sum / count)); // Emits Average
}