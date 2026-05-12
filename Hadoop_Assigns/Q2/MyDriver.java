import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

public class MyDriver {
    public static void main(String[] args) throws Exception {
        if (args.length != 2) {
            System.err.println("Usage: MyDriver <input path> <output path>");
            System.exit(-1);
        }

        Configuration conf = new Configuration();
        
        // Give the job a relevant name
        Job job = Job.getInstance(conf, "Big Data Assignment");
        
        job.setJarByClass(MyDriver.class);

        // --- CHANGE THESE BASED ON ASSIGNMENT ---
        job.setMapperClass(UniqueMapper.class);   // Change to RadioMapper or MovieMapper
        job.setReducerClass(UniqueReducer.class); // Change to RadioReducer or MovieReducer
        
        // Output Key is almost always Text (TrackID or MovieID)
        job.setOutputKeyClass(Text.class);

        // Output Value: Text for Assignments 3 & 4 | FloatWritable for Assignment 5
        job.setOutputValueClass(Text.class); 
        // -----------------------------------------

        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));

        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}