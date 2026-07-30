#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_archive_creation.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/07/30 19:04:41 by ttezcan            #+#    #+#             #
#   Updated: 2026/07/30 19:04:42 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


import sys
import typing


def main() -> None:
    argv_list = sys.argv
    if len(argv_list) != 2:
        print("Usage: ft_ancient_text.py  <file>")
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
            print("Transform data:\n")
            print("---\n")
            lines = content.splitlines(False)
            for i in lines:
                print(f"{i}#")
            print("\n---")
            save_file_name = input("Enter new file name (or empty): ")
        except FileNotFoundError as fnfe:
            print(f"Error opening file'{argv_list[1]}': {fnfe}\n")
            return
        except PermissionError as pe:
            print(f"Error opening file'{argv_list[1]}': {pe}\n")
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
            print(f"Error opening file'{save_file_name}': {fnfe}\n")
        except PermissionError as pe:
            print(f"Error opening file'{save_file_name}': {pe}\n")


if __name__ == "__main__":
    main()
