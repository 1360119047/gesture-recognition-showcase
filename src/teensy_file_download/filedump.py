import serial
import numpy as np
from tqdm import tqdm

def default_mode():
    print("The mode u enter not exist")

def copy_mode(fname=None):
    
    print("entered copy mode")
    
    if fname is None:
        # If no file_to_copy argument is provided, ask the user for input
        fname = input("Please enter the filename you want to copy: ")
    
    print(fname.encode())
    # enter copy mode to download data
    # read spratly ?
    ser.write(b'c ' + fname.encode() + b'\n')
    
    # # recive message if file exist
    # c = ser.read_until(b'\r\n')
    # print(c.decode())
    # if c.decode() == 'file not exist\r\n':  # file not exist
    #     return
    
    # recive filesize
    filesize = int.from_bytes(ser.read(8), byteorder='little', signed=False)
    print(f'file size {filesize}')

    blocksize = 32   # 0-255, unit is KB
    ser.write(blocksize.to_bytes())
    # recive blocksize
    blocksize = int.from_bytes(ser.read(4), byteorder='little', signed=True)
    print(f'confirm block size {blocksize/1024} KB')

    with open('dump.bin', 'wb') as dfile:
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

def delete_mode():
    
    print("entered deleted mode")
    
    # enter filename
    print("please enter the file you want to deleted")
    
    fname = input()
    
    print(fname.encode())
    ser.write(b'x ' + fname.encode() + b'\n')
    
    # recive message
    c = ser.read_until(b'\r\n')
    print(c.decode())
    c = ser.read_until(b'\r\n')
    print(c.decode())
    
def print_mode():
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

    
switch = {
    'c': copy_mode,
    'x': delete_mode,
    'p': print_mode
}

if __name__ == "__main__":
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
    # print(c.decode())

    while True:
        
        user_input = input('enter mode: p:print, c:copy, x:delete\n')
        
        selected_case = switch.get(user_input, default_mode)
        selected_case()    
        
  
    
    