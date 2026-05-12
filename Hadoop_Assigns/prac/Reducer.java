package Hadoop_Assigns.prac;

import java.io.IOException;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;



public class Reducer extends Reducer<Text,IntWritable,Text,IntWritable>{
         
    public void reduce(Text key,Iterable<IntWritable> values,Context context) throws IOException,InterruptedException{

        int totalduration=0;

        for(IntWritable value:values){
            
            totalduration+=value.get();
        }

        context.write(key,new IntWritable(totalduration));

    }
}
