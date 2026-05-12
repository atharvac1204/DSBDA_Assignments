public static class UniqueReducer extends Reducer<Text, Text, Text, Text> {
    public void reduce(Text key, Iterable<Text> values, Context context) throws IOException, InterruptedException {
        HashSet<String> uniqueUsers = new HashSet<String>();
        int totalShares = 0;
        for (Text val : values) {
            String[] data = val.toString().split(",");
            uniqueUsers.add(data[0]); // HashSet automatically handles uniqueness
            totalShares += Integer.parseInt(data[1]);
        }
        context.write(key, new Text("Unique Listeners: " + uniqueUsers.size() + ", Total Shares: " + totalShares));
    }
}