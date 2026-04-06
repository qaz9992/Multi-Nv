import multiNV

if __name__ == '__main__':
    print(multiNV.Software()
          .get_software_name(ret=False)
          .remove_file_extension()) # pyright: ignore[reportAttributeAccessIssue]
