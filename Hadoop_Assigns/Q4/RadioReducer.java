public static class RadioReducer extends Reducer<Text, Text, Text, Text> {
    public void reduce(Text key, Iterable<Text> values, Context context) throws IOException, InterruptedException {
        int radioSum = 0, skipSum = 0;
        for (Text val : values) {
            String[] parts = val.toString().split(",");
            radioSum += Integer.parseInt(parts[0].trim());
            skipSum += Integer.parseInt(parts[1].trim());
        }
        context.write(key, new Text("Radio: " + radioSum + ", Skipped: " + skipSum));
    }
}