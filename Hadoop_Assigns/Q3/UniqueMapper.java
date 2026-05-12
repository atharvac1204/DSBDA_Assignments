public static class UniqueMapper extends Mapper<LongWritable, Text, Text, Text> {
    public void map(LongWritable key, Text value, Context context) throws IOException, InterruptedException {
        String[] parts = value.toString().split(",");
        if (parts.length >= 3) {
            String trackId = parts[1];
            String userId = parts[0];
            int shared = Integer.parseInt(parts[2].trim());
            // Emit TrackID as key, UserID and Shared status as value
            context.write(new Text(trackId), new Text(userId + "," + shared));
        }
    }
}