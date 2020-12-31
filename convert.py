# -*- coding: utf-8 -*-

import os

import subprocess

def run_cmd(cmd):
    p = subprocess.Popen(cmd,
                         stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE,
                         shell=True)
    std_out, std_err = p.communicate()
    if std_err:
        raise ValueError(std_err)
    return std_out

def convert():
    for root, dirs, files in os.walk(os.getcwd()):
        if "/.git/" in root:
            continue
        for file_name in files:
            if file_name in ["test.py"]:
                continue
            file_path = os.path.join(root, file_name)
            cmd = "iconv -f gbk -t UTF-8 {file_path}".format(file_path=file_path)
            try:
                output = run_cmd(cmd)
            except ValueError:
                pass
            else:
                if not output:
                    continue
                with open(file_path, "w+") as f:
                    f.write(output)


if __name__ == "__main__":
    convert()
