def isHappy(n):
  def sum_of_squares(n):
    return sum([int(i)**2 for i in str(n)])

  history = []
  next = 0

  while (next != 1):
    next = sum_of_squares(n)
    if (next in history):
      return False

    history.append(next)
    n = next
    
  return True


if __name__ == "__main__":
  sample0_output = isHappy(19)
  sample1_output = isHappy(2)
  
  with open("/app/bind_mount/output.txt", "w") as f:
    f.write(f"19: {sample0_output}\n")
    f.write(f"2: {sample1_output}\n")
    
  print("Results saved to /app/bind_mount/output.txt")