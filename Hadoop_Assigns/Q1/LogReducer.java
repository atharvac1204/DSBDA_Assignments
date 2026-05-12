package mrLogFile_demo;

import java.io.IOException;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;

public class LogReducer extends Reducer<Text, IntWritable, Text, IntWritable> {
    @Override
    public void reduce(Text key, Iterable<IntWritable> values, Context context) throws IOException, InterruptedException {
        int totalDuration = 0;

        for (IntWritable val : values) {
            totalDuration += val.get(); // Fixed: use 'val', not 'values'
        }
        context.write(key, new IntWritable(totalDuration));
    }
}