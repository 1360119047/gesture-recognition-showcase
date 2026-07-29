"""
teensy_file_driver
"""

import os
import serial
import numpy as np
from tqdm import tqdm
import re

# remove .RAW
# replace symbol with _
# trial_3/MIC.RAW -> trial_3_MIC 
def restuct_name(input_string):
    # Use a regular expression to remove non-alphanumeric characters
    input_string = input_string.split(".")[0]
    cleaned_string = re.sub(r'[^a-zA-Z0-9]', '_', input_string)
    return cleaned_string

def copy_mode(ser , fname):
    
    print("entered copy mode")
    
    print(fname.encode())
    # enter copy mode to download data
    # read spratly ?
    ser.write(b'c ' + fname.encode() + b'\n')
    
    # recive filesize
    filesize = int.from_bytes(ser.read(8), byteorder='little', signed=False)
    print(f'file size {filesize}')

    blocksize = 32   # 0-255, unit is KB
    ser.write(blocksize.to_bytes())
    # recive blocksize
    blocksize = int.from_bytes(ser.read(4), byteorder='little', signed=True)
    print(f'confirm block size {blocksize/1024} KB')

    # rename and put it in the data folder
    output_folder = "..\data"
    # output_folder = "data" # for testing
    address =  os.path.join(output_folder, restuct_name(fname))
    
    with open(address + '.bin', 'wb') as dfile:
        recvsize = 0
        with tqdm(total=filesize) as pbar:
            while recvsize < filesize:
                if blocksize < filesize-recvsize:
                    block = ser.read(blocksize)
                    recvsize += blocksize
                    pbar.update(blocksize)
                else:
                    block = ser.read(filesize-recvsize)
                    recvsize += filesize-recvsize
                    pbar.update(filesize)
                    # any?
                ser.write(b'c')
                dfile.write(block)
    
        print('download completed')
        print(ser.in_waiting)

def delete_mode(ser, fname):
    
    print("entered deleted mode")
    
    
    print(fname.encode())
    ser.write(b'x ' + fname.encode() + b'\n')
    
    # recive message
    c = ser.read_until(b'\r\n')
    print(c.decode())
    c = ser.read_until(b'\r\n')
    print(c.decode())
    
def print_mode(ser):
    # pritn dir
    ser.write(b'p\n')
    # dir_name/
    #   file_name           size  date(Hour/Min Month-Day-Year) )
    
    txt = ser.read_until(b'print done\r\n')
    
    # pritn everything
    print(txt.decode())
    
    return txt.decode() 
    
def setup():
    while True:
        try:
            ser = serial.Serial('COM5', baudrate=2112400)
        except serial.SerialException:
            pass
        else:
            print("fail connected try again")
            break


    # c = ser.read_until(b'f: file dump mode\r\n')
    # print(c.decode())

    # entet file dump mode
    ser.write(b'f\n')
    c = ser.read_until(b'card initialized.\r\n')
    
    print("card initialized")
    return ser

    
switch = {
    'c': copy_mode,
    'x': delete_mode,
    'p': print_mode
}
