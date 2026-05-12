public static class MovieMapper extends Mapper<LongWritable, Text, Text, IntWritable> {
    public void map(LongWritable key, Text value, Context context) throws IOException, InterruptedException {
        String[] parts = value.toString().split(","); // Adjust delimiter if \t
        if (parts.length >= 3) {
            String movieId = parts[1];
            int rating = Integer.parseInt(parts[2].trim());
            context.write(new Text(movieId), new IntWritable(rating));
        }
    }
}