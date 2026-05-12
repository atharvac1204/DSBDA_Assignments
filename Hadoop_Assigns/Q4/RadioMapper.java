public static class RadioMapper extends Mapper<LongWritable, Text, Text, Text> {
    public void map(LongWritable key, Text value, Context context) throws IOException, InterruptedException {
        String[] parts = value.toString().split(",");
        if (parts.length >= 5) {
            String trackId = parts[1];
            String radio = parts[3]; // Column 4
            String skip = parts[4];  // Column 5
            context.write(new Text(trackId), new Text(radio + "," + skip));
        }
    }
}