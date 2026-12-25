def convert(answer):
    """Turn a text into a number, and say which parts of the try ran."""
    try:
        number = int(answer)
    except ValueError:
        print(f"  except: {answer} is not a number")
    else:
        print(f"  else: twice the number is {number * 2}")
    finally:
        print("  finally: always runs")


print("With 21:")
convert("21")
print("With x:")
convert("x")
