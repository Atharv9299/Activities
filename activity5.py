import math

def calculate_circumference(radius):
  """
  Calculates the circumference of a circle given its radius.

  Args:
    radius: A numerical value representing the radius of the circle.

  Returns:
    The circumference of the circle.
  """
  circumference = 2 * math.pi * radius
  return circumference

# Example usage:
radius1 = 5
circumference1 = calculate_circumference(radius1)
print(f"The circumference of a circle with radius {radius1} is: {circumference1}")

radius2 = 10.5
circumference2 = calculate_circumference(radius2)
print(f"The circumference of a circle with radius {radius2} is: {circumference2}")