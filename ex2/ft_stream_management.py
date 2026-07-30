#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_stream_management.py                             :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/07/30 19:04:47 by ttezcan            #+#    #+#             #
#   Updated: 2026/07/30 19:04:49 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


import sys
import typing


def main() -> None:
    argv_list = sys.argv
    if len(argv_list) != 2:
        print("Usage: ft_stream_management.py  <file>")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{argv_list[1]}'")
        try:
            file: typing.IO[str] = open(argv_list[1], "r")
            print("---\n")
            content = file.read()
            print(content)
            file.close()
            print("---\n")
            print(f"File '{argv_list[1]}' closed.\n")
            print("Transform data:\n", end="")
            print("---\n")
            lines = content.splitlines(False)
            for i in lines:
                print(f"{i}#")
            print("\n---")
            print("Enter new file name (or empty): ", end="")
            sys.stdout.flush()
            save_file_name = sys.stdin.readline().rstrip("\n")
        except FileNotFoundError as fnfe:
            print(
                f"[STDERR] Error opening file '{argv_list[1]}': {fnfe}\n",
                file=sys.stderr,
                end="",
            )
            return
        except PermissionError as pe:
            print(
                f"[STDERR] Error opening file '{argv_list[1]}': {pe}\n",
                file=sys.stderr,
                end="",
            )
            return
        try:
            if save_file_name == "":
                print("Not saving data.")
            else:
                print(f"Saving data to '{save_file_name}'")
                new_file = open(save_file_name, "w")
                for i in lines:
                    new_file.write(f"{i}#\n")
                print(f"Data saved in file '{save_file_name}'.")
                new_file.close()
        except FileNotFoundError as fnfe:
            print(
                f"[STDERR] Error opening file '{save_file_name}': "
                f"{fnfe}\nData not saved.",
                file=sys.stderr,
                end="",
            )
        except PermissionError as pe:
            print(
                f"[STDERR] Error opening file '{save_file_name}': "
                f"{pe}\nData not saved.",
                file=sys.stderr,
                end="",
            )


if __name__ == "__main__":
    main()
