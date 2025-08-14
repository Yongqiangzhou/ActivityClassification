clc;
clear; %每次必须清除之前保留的数据，否则提示步长不匹配的问题
close all;

file_path =  'C:\Users\20167\Documents\MATLAB\bsnToCsv\csvOutput\2024.12.07轨迹简单动作实验\';%输入文件夹路径
out_path = 'C:\Users\20167\Documents\MATLAB\bsnToCsv\csvOutput\2024.12.07轨迹简单动作实验\' ;%输出文件夹
vid_path_list = dir(strcat(file_path,'*.1bsn'));%获取该文件夹中所有.1bsn格式的文件
vid_num = length(vid_path_list);%获取文件总数

if vid_num >    0
    for pn = 1:vid_num %逐一读取
        vid_name = vid_path_list(pn).name;% 节点名
        fprintf('%d %s\n',pn,strcat(file_path,vid_name));%逐一进行处理
        filepath=strcat(file_path,vid_name);
        f1=fopen(filepath,'r');
        A=fread(f1);
        Length=ftell(f1);%获取文件大小
        packet_Length=24;
        File_sample_num=fix((Length-24)/(4+packet_Length));%文件总的采样点个数
        Featurenum=fix(File_sample_num/100);

        c=A(5:28,1);
        m=33;

        for i=1:File_sample_num-1
            b=A(m:m+23,1);
            m=m+28;
            c=[c,b];
        end
        c=c';
        
        %将读取到的数组内容转换成对应的数据
        for i=1:File_sample_num
            Acc_X_H(i)=c(i,1)+c(i,2)*256;
            Acc_Y_H(i)=c(i,3)+c(i,4)*256;
            Acc_Z_H(i)=c(i,5)+c(i,6)*256;
            Gyr_X_H(i)=c(i,7)+c(i,8)*256;
            Gyr_Y_H(i)=c(i,9)+c(i,10)*256;
            Gyr_Z_H(i)=c(i,11)+c(i,12)*256;
            Mag_X_H(i)=c(i,13)*256+c(i,14);
            Mag_Y_H(i)=c(i,15)*256+c(i,16);
            Mag_Z_H(i)=c(i,17)*256+c(i,18);
            Pitch_H(i)=c(i,19)+c(i,20)*256;
            Roll_H(i)=c(i,21)+c(i,22)*256;
            Yaw_H(i)=c(i,23)+c(i,24)*256;
        
        
        %将各单轴的二进制数据转换为十进制数据
        if Acc_X_H(i)>32767
            Acc_X(i)=(Acc_X_H(i)-65535)*8/32768;
        else
            Acc_X(i)=Acc_X_H(i)*8/32768;
        end
        if Acc_Y_H(i)>32767
            Acc_Y(i)=(Acc_Y_H(i)-65535)*8/32768;
        else
            Acc_Y(i)=Acc_Y_H(i)*8/32768; 
        end
        if Acc_Z_H(i)>32767
            Acc_Z(i)=(Acc_Z_H(i)-65535)*8/32768;
        else
            Acc_Z(i)=Acc_Z_H(i)*8/32768;     
        end
        
        if Gyr_X_H(i)>32767
            Gyr_X(i)=(Gyr_X_H(i)-65535)*1000/32768 * 2;
        else
            Gyr_X(i)=Gyr_X_H(i)*1000/32768 * 2;
        end
        if Gyr_Y_H(i)>32767
            Gyr_Y(i)=(Gyr_Y_H(i)-65535)*1000/32768 * 2;
        else
            Gyr_Y(i)=Gyr_Y_H(i)*1000/32768 * 2;
        end
        if Gyr_Z_H(i)>32767
            Gyr_Z(i)=(Gyr_Z_H(i)-65535)*1000/32768 * 2;
        else
            Gyr_Z(i)=Gyr_Z_H(i)*1000/32768 * 2;    
        end
        
        if Mag_X_H(i)>32767
            Mag_X(i)=(Mag_X_H(i)-65535)*0.1;
        else
            Mag_X(i)=Mag_X_H(i)*0.1;
        end
        if Mag_Y_H(i)>32767
            Mag_Y(i)=(Mag_Y_H(i)-65535)*0.1;
        else
            Mag_Y(i)=Mag_Y_H(i)*0.1;
            end
        if Mag_Z_H(i)>32767
            Mag_Z(i)=(Mag_Z_H(i)-65535)*0.1;
        else
            Mag_Z(i)=Mag_Z_H(i)*0.1;   
        end   
        data=[Acc_X;Acc_Y;Acc_Z;Gyr_X;Gyr_Y;Gyr_Z;Mag_X;Mag_Y;Mag_Z];
        data=data'; 
        end
        
        
        for i=1:File_sample_num
            Acc(i) = (Acc_X(i).^2 + Acc_Y(i).^2 + Acc_Z(i).^2).^(1/2);%鍚堝姞閫熷害锛堜緷鎹?鍦板啿鍑伙級
            if Pitch_H(i)>32767
            Pitch(i)=(Pitch_H(i)-65536)/100;
            else 
            Pitch(i)=Pitch_H(i)/100;
            end
            if Roll_H(i)>32767
            Roll(i)=(Roll_H(i)-65536)/100;
            else 
             Roll(i)=Roll_H(i)/100;
            end
        %     Yaw(i)=Yaw_H(i)/100;
            if Yaw_H(i)>32767
            Yaw(i)=(Yaw_H(i)-65536)/10;
            else
            Yaw(i)=Yaw_H(i)/10;
            end
        end        


        fs=1;
        t=(0:1/fs:(File_sample_num-1)/fs);
        %hr注：输出我所需要的角度到csv文件
        
        %降采样处理：从100hz降到30Hz
        % 为啥要降采样？
        % t = resample(t,30,100);
        % Pitch = resample(Pitch,30,100);
        % Roll = resample(Roll,30,100);
        % Yaw = resample(Yaw,30,100);
        % Acc = resample(Acc,30,100);
        % Acc_X = resample(Acc_X,30,100);
        % Acc_Y = resample(Acc_Y,30,100);
        % Acc_Z = resample(Acc_Z,30,100);
        % Gyr_X = resample(Gyr_X,30,100);
        % Gyr_Y = resample(Gyr_Y,30,100);
        % Gyr_Z = resample(Gyr_Z,30,100);
        % Mag_X = resample(Mag_X,30,100);
        % Mag_Y = resample(Mag_Y,30,100);
        % Mag_Z = resample(Mag_Z,30,100);

        ti=["Time";"Pitch";"Roll";"Yaw";"Acc";"Acc_X";"Acc_Y";"Acc_Z";"Gyr_X";"Gyr_Y";"Gyr_Z";"Mag_X";"Mag_Y";"Mag_Z"];
        out_m = [t;Pitch;Roll;Yaw;Acc;Acc_X;Acc_Y;Acc_Z;Gyr_X;Gyr_Y;Gyr_Z;Mag_X;Mag_Y;Mag_Z];
        out_m = [ti out_m];
        out = transpose(out_m);
        
        writematrix(out,strcat(out_path,vid_name,".csv"));        
        
        clearvars -except file_path out_path vid_path_list vid_num pn 
        %clear A Acc Acc_X Acc_X_H Acc_Y Acc_Y_H Acc_Z Acc_Z_H b c data f1 Featurenum File_sample_num filepath fs Gyr_X Gry_X_H Gyr_Y Gyr_Y_H Gry_Z Gry_Z_H i Length m Mag_X Mag_X_H Mag_Y Mag_Y_H Mag_Z Mag_Z_H out out_m packet_Length Pitch Pitch_H Roll Roll_H t ti Yaw Yaw_H ;
     end
end
clear;
fclose all;

%"Acc_X";"Acc_Y";"Acc_Z";"Gyr_X";"Gyr_Y";"Gyr_Z";"Mag_X";"Mag_Y";"Mag_Z";




