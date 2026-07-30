#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_ancient_text.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/07/30 19:04:37 by ttezcan            #+#    #+#             #
#   Updated: 2026/07/30 19:04:39 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


import sys
import typing


def main() -> None:
    argv_list = sys.argv
    if len(argv_list) != 2:
        print("Usage: ft_ancient_text.py  <file>")
    else:
        print("=== Cyber Archieves Recovery ===")
        print(f"Accessing file '{argv_list[1]}'")
        try:
            file: typing.IO[str] = open(argv_list[1], "r")
            print("---\n")
            content = file.read()
            print(content)
            file.close()
            print("---")
            print(f"File '{argv_list[1]}' closed.")
        except FileNotFoundError as fnfe:
            print(f"Error opening file'{argv_list[1]}': {fnfe}\n")
        except PermissionError as pe:
            print(f"Error opening file'{argv_list[1]}': {pe}\n")


if __name__ == "__main__":
    main()
