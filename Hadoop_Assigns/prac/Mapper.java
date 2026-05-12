package Hadoop_Assigns.prac;

import java.io.IOException;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;
import org.w3c.dom.Text;



public class Mapper extends Mapper<LongWritable,Text,Text,IntWritable>{

    private Text userId=new Text();
    private IntWritable duration=new IntWritable();


    
    @Override
    public void map(LongWritable key,Text value,Context context) throws IOException,InterruptedException{

        String[] parts=value.toString().split(",");
        

        if(parts.length>=3){

            userId.set(parts[0]);
            duration.set(Integer.parseInt(parts[3].trim())));
            context.write(userId,duration);


        }



    }
    
}
