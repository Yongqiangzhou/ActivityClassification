import os
import struct
import numpy as np
import pandas as pd
import glob


def bsn_to_csv(input_file, output_file):
    """
    Converts a single .1bsn file to a .csv file.
    """
    print(f"Processing {input_file}...")
    try:
        with open(input_file, 'rb') as f:
            content = f.read()
    except IOError as e:
        print(f"Error opening file {input_file}: {e}")
        return

    file_size = len(content)
    packet_data_len = 24
    packet_total_len = 28  # 24 bytes data + 4 bytes gap

    # This calculation is based on the provided MATLAB script.
    # It assumes a 24-byte header and determines the number of samples.
    if file_size < (packet_total_len + 24):
        print(f"File {input_file} is too small to contain any data.")
        return
        
    num_samples = (file_size - 24) // packet_total_len

    if num_samples <= 0:
        print(f"No samples found in {input_file}.")
        return

    records = []
    for i in range(num_samples):
        # Data packets start at an offset of 4, with a stride of 28 bytes.
        offset = 4 + i * packet_total_len
        packet = content[offset:offset + packet_data_len]

        if len(packet) < packet_data_len:
            print(f"Warning: Truncated packet at index {i} in {input_file}. Stopping conversion for this file.")
            break

        # The packet contains 12 little-endian signed short integers.
        # < : little-endian
        # 12h: 12 signed short integers (2 bytes each)
        try:
            values = struct.unpack('<12h', packet)
            records.append(values)
        except struct.error:
            print(f"Warning: Could not unpack data for packet at index {i} in {input_file}. Stopping conversion.")
            break
            
    if not records:
        print(f"No valid records could be extracted from {input_file}")
        return

    df = pd.DataFrame(records, columns=[
        'Acc_X_H', 'Acc_Y_H', 'Acc_Z_H',
        'Gyr_X_H', 'Gyr_Y_H', 'Gyr_Z_H',
        'Mag_X_H', 'Mag_Y_H', 'Mag_Z_H',
        'Pitch_H', 'Roll_H', 'Yaw_H'
    ])

    # Convert raw sensor data to physical units, as per the MATLAB script.
    # Note: The MATLAB script has inconsistencies in signed integer conversion.
    # This Python script uses standard signed integer handling which is equivalent to
    # the correct conversion logic seen for Pitch/Roll/Yaw in the .m file.

    # Accelerometer (g)
    df['Acc_X'] = df['Acc_X_H'] * 8 / 32768
    df['Acc_Y'] = df['Acc_Y_H'] * 8 / 32768
    df['Acc_Z'] = df['Acc_Z_H'] * 8 / 32768

    # Gyroscope (dps)
    df['Gyr_X'] = df['Gyr_X_H'] * 2000 / 32768
    df['Gyr_Y'] = df['Gyr_Y_H'] * 2000 / 32768
    df['Gyr_Z'] = df['Gyr_Z_H'] * 2000 / 32768

    # Magnetometer (uT)
    df['Mag_X'] = df['Mag_X_H'] * 0.1
    df['Mag_Y'] = df['Mag_Y_H'] * 0.1
    df['Mag_Z'] = df['Mag_Z_H'] * 0.1

    # Euler Angles (degrees)
    df['Pitch'] = df['Pitch_H'] / 100.0
    df['Roll'] = df['Roll_H'] / 100.0
    df['Yaw'] = df['Yaw_H'] / 10.0

    # Total Acceleration
    df['Acc'] = np.sqrt(df['Acc_X']**2 + df['Acc_Y']**2 + df['Acc_Z']**2)

    # Add time column
    df.insert(0, 'Time', range(len(df)))

    # Select and order columns for the output CSV file
    output_columns = [
        "Time", "Pitch", "Roll", "Yaw", "Acc",
        "Acc_X", "Acc_Y", "Acc_Z", "Gyr_X", "Gyr_Y", "Gyr_Z",
        "Mag_X", "Mag_Y", "Mag_Z"
    ]
    output_df = df[output_columns]

    # Save to CSV
    output_df.to_csv(output_file, index=False)
    print(f"Successfully converted {input_file} to {output_file}")


def main():
    """
    Finds all .1bsn files in the current directory and its subdirectories
    and converts them to .csv files.
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Using glob to find files in current and subdirectories
    # The '/**/' part makes the search recursive.
    search_pattern = os.path.join(script_dir, '**', '*.1bsn')
    
    bsn_files = glob.glob(search_pattern, recursive=True)

    if not bsn_files:
        print("No .1bsn files found to convert.")
        return

    for bsn_file in bsn_files:
        # The output file will have the same name, with an added .csv extension
        output_file = bsn_file + '.csv'
        bsn_to_csv(bsn_file, output_file)


if __name__ == '__main__':
    main() 