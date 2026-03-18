def SmallestElement(arr, n):
  min = arr[0]
  for i in range(1, n):
    if arr[i] < min:
      min = arr[i]
  return min
if __name__ == "__main__":
  arr1 = [3, 6, 9, 1, 5, 0]
  n=len(arr1)
  min=SmallestElement(arr1, n)
  print(f"the smallest number is : {min}")
