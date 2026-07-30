#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_vault_security.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/07/30 19:04:51 by ttezcan            #+#    #+#             #
#   Updated: 2026/07/30 19:05:17 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def secure_archive(
    file_name: str, action: str = "r", content: str = ""
) -> tuple[bool, str]:
    if action == "r":
        try:
            with open(file_name, action) as file:
                return (True, file.read())
        except FileNotFoundError as fnfe:
            return (False, str(fnfe))
        except PermissionError as pe:
            return (False, str(pe))
    elif action == "w":
        try:
            with open(file_name, action) as file:
                file.write(content)
                return (True, "Content successfully written to file")
        except FileNotFoundError as fnfe:
            return (False, str(fnfe))
        except PermissionError as pe:
            return (False, str(pe))
    else:
        return (False, "Invalid Usage")


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(f"{secure_archive('/not/existing/file')}\n")
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(f"{secure_archive('/etc/master.passwd')}\n")
    print("Using 'secure_archive' to read from a regular file:")
    data = secure_archive("ancient_fragment.txt")
    print(f"{data}\n")
    print("Using 'secure_archive' to write previous content to a new file:")
    print(f"{secure_archive('new_file', 'w', data[1])}")


if __name__ == "__main__":
    main()
