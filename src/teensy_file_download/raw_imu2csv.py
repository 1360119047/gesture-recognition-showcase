import struct
import csv
import os
import sys

def unpack_imu_data(file_path):
    #Tesing open file
    try:
        with open(file_path, 'rb') as file:
            print(f"File '{file_path}' opened successfully.")
    except:   
        print(f"Error: File '{file_path}' not found.")
        return

    # **************get the name************* 
    # Extract the base name (file name without directory)
    file_name = os.path.basename(file_path)
    # Remove the file extension (.bin)
    csvname = os.path.splitext(file_name)[0]
    # **************get the name************* 
    
    csv_path = csvname + ".csv"
    
    with open(file_path, 'rb') as file, open(csv_path, 'w', newline='') as csv_file:
        csv_writer = csv.writer(csv_file)

        # Write CSV header
        csv_writer.writerow(['Data'])
        # # Read the file size
        # file_size_bytes = file.read(8)
        # file_size = struct.unpack('<Q', file_size_bytes)[0]
        # print(f'File size: {file_size} bytes')

        # Read and print IMU data
        while True:
            acc_data = file.read(6)
            if not acc_data:
                break  # End of file

            # Unpack the 6 bytes as three 16-bit integers (little-endian)
            acc_x, acc_y, acc_z = struct.unpack('<hhh', acc_data)

            # Read Gyroscope data
            gyro_data = file.read(6)
            gyro_x, gyro_y, gyro_z = struct.unpack('<hhh', gyro_data)

            # Read Angle data
            angle_data = file.read(6)
            angle_x, angle_y, angle_z = struct.unpack('<hhh', angle_data)

            # Read Magnetometer data
            mag_data = file.read(6)
            mag_x, mag_y, mag_z = struct.unpack('<hhh', mag_data)

            # Print or process the IMU data as needed
            print(f'Acceleration: X: {acc_x}, Y: {acc_y}, Z: {acc_z}, '
                  f'Gyroscope: X: {gyro_x}, Y: {gyro_y}, Z: {gyro_z}, '
                  f'Angle: X: {angle_x}, Y: {angle_y}, Z: {angle_z}, '
                  f'Magnetometer: X: {mag_x}, Y: {mag_y}, Z: {mag_z}')
            
            csv_writer.writerow([f'Acceleration: X: {acc_x}, Y: {acc_y}, Z: {acc_z}, '
                                 f'Gyroscope: X: {gyro_x}, Y: {gyro_y}, Z: {gyro_z}, '
                                 f'Angle: X: {angle_x}, Y: {angle_y}, Z: {angle_z}, '
                                 f'Magnetometer: X: {mag_x}, Y: {mag_y}, Z: {mag_z}'])

            
            

if __name__ == "__main__":
    # if len(sys.argv) != 2:
    #     print("Usage: python extract_imu_data.py <input_file_path> <output_csv_path>")
    #     sys.exit(1)
    # file_path = sys.argv[1]
    
    
    # file_path = "data/trial_0_IMU.bin"  # path for testing
    file_path = "data/t1_IMU.RAW"  # path for testing
    # file_path = "imu.bin" 
    
    print(os.getcwd())
    unpack_imu_data(file_path)
    
