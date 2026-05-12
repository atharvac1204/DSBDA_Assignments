public static class MovieReducer extends Reducer<Text, IntWritable, Text, FloatWritable> {
    public void reduce(Text key, Iterable<IntWritable> values, Context context) throws IOException, InterruptedException {
        float sum = 0;
        int count = 0;
        for (IntWritable val : values) {
            sum += val.get();
            count++;
        }
        float avg = sum / count;
        if (avg >= 4.0) { // Simple "Recommendation" logic
            context.write(key, new FloatWritable(avg));
        }
    }
}