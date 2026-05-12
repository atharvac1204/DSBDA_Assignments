package Hadoop_Assigns.prac;


import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;
import org.w3c.dom.Text;

import mrLogFile_demo.LogMapper;

import org.apache.hadoop.fs.Path;


public class Driver {

    public static void main(String[] args) {

        Configuration conf=new Configuration();

        Job job=Job.getInstance(conf,"User Log Info");

        job.setJarByClass(LogDriver.class);
        job.setMapperClass(LogMapper.class);
        job.setReducerClass(LogReducer.class);

        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(IntWritable.class);
    
        FileInputFormat.addInputPath(job,new Path(args[0]));
        FileOutputFormat.setOutputPath(job,new Path(args[1]));


        System.exit(job.waitForCompletion(true)?0:1);

        
    }
    
}
