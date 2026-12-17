# -*- coding: utf-8 -*-
"""Mathematics concept-seed banks, ordered to the WAEC/BECE JSS3 syllabus.

Each bank holds 40 concept seeds:
    (english_label, correct_answer, [d1, d2, d3], explanation)

Labels are noun phrases so they slot naturally into the topic-specific
question templates ("What is {q}?", "Find {q}." etc.).
generate_math_batches.py cycles each bank through its 7 templates to
produce 250 unique stems per topic.

Topic order follows the JSS3 syllabus:
    1. Number System
    2. Algebra
    3. Geometry & Mensuration
    4. Data Handling & Probability
"""

# ---------------------------------------------------------------------------
# Number System  (40 seeds)
# ---------------------------------------------------------------------------
NUMS_SEEDS = [
    ("the prime factors of 84", "2 x 2 x 3 x 7", ["2 x 3 x 4 x 2", "2 x 4 x 11", "4 x 3 x 7"], "84 = 2 x 42 = 2 x 2 x 21 = 2 x 2 x 3 x 7."),
    ("the HCF of 12 and 18", "6", ["4", "8", "12"], "The common factors of 12 and 18 are 1, 2, 3, 6; the highest is 6."),
    ("the LCM of 4 and 6", "12", ["8", "18", "24"], "The first multiple both 4 and 6 share is 12."),
    ("15% of 200", "30", ["25", "35", "40"], "15% of 200 = 15/100 x 200 = 30."),
    ("the square root of 144", "12", ["11", "14", "16"], "12 x 12 = 144."),
    ("the cube of 3", "27", ["9", "33", "64"], "3 x 3 x 3 = 27."),
    ("the product of 7 and 8", "56", ["54", "58", "64"], "7 x 8 = 56."),
    ("the result of 48 divided by 6", "8", ["6", "7", "9"], "48 / 6 = 8."),
    ("3.456 rounded to 2 decimal places", "3.46", ["3.45", "3.47", "3.5"], "The third decimal 6 rounds 3.456 up to 3.46."),
    ("3/4 as a decimal", "0.75", ["0.34", "0.43", "0.74"], "3 divided by 4 is 0.75."),
    ("15% written as a fraction", "3/20", ["15/2", "3/4", "15/10"], "15% = 15/100, which simplifies to 3/20."),
    ("the number of factors of 12", "6", ["4", "5", "7"], "The factors of 12 are 1, 2, 3, 4, 6, 12, so there are 6."),
    ("the smallest prime number", "2", ["1", "3", "4"], "Two is the smallest and only even prime number."),
    ("the classification of the number 17", "a prime", ["a composite", "an even", "a square"], "Seventeen has only the factors 1 and 17."),
    ("24 written in standard form", "2.4 x 10 to the power 1", ["2.4 x 10 to the power 2", "4.2 x 10 to the power 1", "24 x 10 to the power 0"], "24 = 2.4 x 10, one step down."),
    ("the value of 10 squared", "100", ["20", "50", "1000"], "10 x 10 = 100."),
    ("the value of 2 cubed", "8", ["4", "6", "12"], "2 x 2 x 2 = 8."),
    ("the sum of 0.6 and 0.25", "0.85", ["0.8", "0.851", "0.75"], "Align the decimal points: 0.60 + 0.25 = 0.85."),
    ("the result of 1 minus 0.48", "0.52", ["0.48", "0.58", "0.42"], "1.00 - 0.48 = 0.52."),
    ("3/8 as a decimal", "0.375", ["0.357", "0.425", "0.370"], "3 divided by 8 is 0.375."),
    ("25% of 40", "10", ["12", "15", "25"], "A quarter of 40 is 10."),
    ("30% of 90", "27", ["26", "29", "36"], "30% of 90 = 3/10 x 90 = 27."),
    ("the selling price after a 20% discount on 50 naira", "40", ["38", "30", "35"], "20% of 50 is 10, so 50 - 10 = 40."),
    ("the value of 2 squared plus 3 squared", "13", ["25", "11", "24"], "4 + 9 = 13."),
    ("the result of 100 minus 37", "63", ["67", "53", "73"], "100 - 37 = 63."),
    ("the product of 14 and 12", "168", ["148", "188", "178"], "14 x 12 = 168."),
    ("the result of 81 divided by 9", "9", ["8", "11", "7"], "9 x 9 = 81."),
    ("the value of 5 x 5 x 5", "125", ["105", "150", "225"], "5 cubed is 125."),
    ("the square of 7", "49", ["42", "56", "21"], "7 x 7 = 49."),
    ("the number of digits in 10000", "5", ["4", "6", "10"], "Ten thousand has five digits: 1 and four zeros."),
    ("the sum of 3/5 and 1/5", "4/5", ["2/5", "1", "4/10"], "Same denominators: add the tops to get 4/5."),
    ("two thirds of 9", "6", ["4", "5", "7"], "9 / 3 = 3, then 3 x 2 = 6."),
    ("the Roman numeral IX", "9", ["8", "40", "4"], "I before X means 10 - 1 = 9."),
    ("the Roman numeral XLII", "42", ["38", "48", "52"], "XL is 40 and II is 2, so 42."),
    ("760 written in standard form", "7.6 x 10 to the power 2", ["76 x 10 to the power 1", "0.76 x 10 to the power 3", "7.6 x 10 to the power 3"], "Move the decimal two places to get 7.6 x 100."),
    ("the square of 9", "81", ["72", "99", "76"], "9 x 9 = 81."),
    ("the cube root of 64", "4", ["3", "6", "8"], "4 x 4 x 4 = 64."),
    ("the value of 12 plus 8 times 3", "36", ["60", "30", "44"], "Multiply first: 8 x 3 = 24, then 12 + 24 = 36."),
    ("the result of 144 divided by 12", "12", ["10", "14", "24"], "12 x 12 = 144."),
    ("the value of 120 divided by 10", "12", ["10", "14", "24"], "120 / 10 = 12."),
]

NUMS_TEMPLATES = [
    "What is {q}?",
    "Find {q}.",
    "Determine {q}.",
    "Calculate {q}.",
    "Which option equals {q}?",
    "Select the correct value of {q}.",
    "Pick the right answer for {q}.",
]

# ---------------------------------------------------------------------------
# Algebra  (40 seeds)
# ---------------------------------------------------------------------------
ALG_SEEDS = [
    ("the value of x in x + 5 = 12", "7", ["6", "8", "17"], "Subtract 5 from both sides: 12 - 5 = 7."),
    ("the value of x in 3x = 21", "7", ["6", "3", "14"], "Divide both sides by 3: 21 / 3 = 7."),
    ("the value of x in x / 4 = 6", "24", ["2", "10", "30"], "Multiply both sides by 4: 6 x 4 = 24."),
    ("the simplified form of 2a + 3a", "5a", ["6a", "5a squared", "6"], "Add the like terms: 2 + 3 = 5, so 5a."),
    ("the expansion of (x + 2)(x + 3)", "x squared + 5x + 6", ["x squared + 6x + 5", "x squared + 5x + 5", "2x squared + 6x + 6"], "FOIL: x times x, x times 3, 2 times x, 2 times 3, then combine 3x + 2x."),
    ("the value of 2x squared when x = 3", "18", ["12", "36", "15"], "Square first: 3 squared is 9, then 2 x 9 = 18."),
    ("the value of x in 5x - 2 = 13", "3", ["2", "5", "4"], "Add 2 to get 5x = 15, then divide by 5."),
    ("the next term in the pattern 2, 4, 6, 8", "10", ["9", "11", "12"], "Each term adds 2."),
    ("the next term in the pattern 1, 3, 9, 27", "81", ["36", "54", "72"], "Each term is multiplied by 3."),
    ("the common difference of 3, 7, 11, 15", "4", ["3", "5", "6"], "Each term is 4 more than the previous one."),
    ("the common ratio of 4, 12, 36", "3", ["2", "8", "4"], "Each term is multiplied by 3."),
    ("the value of y in y - 4 = 9", "13", ["5", "8", "15"], "Add 4 to both sides: 9 + 4 = 13."),
    ("the expanded form of 4(x + 1)", "4x + 4", ["4x + 1", "5x + 4", "4x + 5"], "Distribute the 4 across both terms."),
    ("the value of x in 2x + 1 = 9", "4", ["5", "8", "3"], "Subtract 1: 2x = 8, then divide by 2."),
    ("the value of x in x / 2 = 10", "20", ["5", "15", "12"], "Multiply both sides by 2: 10 x 2 = 20."),
    ("the next term in the pattern 5, 10, 15", "20", ["18", "25", "12"], "Each term adds 5."),
    ("the value of x when 4x = x + 9", "3", ["9", "12", "4"], "Bring x across: 3x = 9, so x = 3."),
    ("the simplified form of (x + 3) - (x - 3)", "6", ["x + 6", "0", "3"], "x cancels, leaving 3 + 3 = 6."),
    ("the value of a squared + b when a = 2 and b = 3", "7", ["9", "13", "6"], "2 squared is 4, then 4 + 3 = 7."),
    ("the value of 2(x - 3) when x = 5", "4", ["8", "14", "2"], "5 - 3 = 2, then 2 x 2 = 4."),
    ("the value of x in 7 = x + 4", "3", ["11", "4", "2"], "Subtract 4 from 7."),
    ("the first term of the pattern 3n", "3", ["0", "1", "6"], "Substitute n = 1: 3 x 1 = 3."),
    ("the value of x in 100 - x = 75", "25", ["20", "35", "75"], "x = 100 - 75 = 25."),
    ("the value of x in 6x = 30", "5", ["6", "4", "10"], "30 / 6 = 5."),
    ("the value of x in x + x = 10", "5", ["10", "20", "4"], "2x = 10, so x = 5."),
    ("the simplified form of 3x + 2x - x", "4x", ["5x", "6x", "3x"], "3 + 2 - 1 = 4, so 4x."),
    ("the value of x squared when x = 4", "16", ["8", "64", "12"], "4 x 4 = 16."),
    ("the next term in the pattern 1, 4, 9, 16", "25", ["20", "27", "36"], "These are square numbers, so next is 5 squared."),
    ("the next term in the pattern 1, 2, 4, 8", "16", ["12", "14", "32"], "Each term doubles."),
    ("the next term in the pattern 10, 20, 30", "40", ["35", "45", "50"], "Each term adds 10."),
    ("the value of a when 2a = 10", "5", ["4", "8", "2"], "Divide both sides by 2."),
    ("the value of x in 2(x + 3) = 10", "2", ["4", "1", "5"], "x + 3 = 5, so x = 2."),
    ("the value of 3a - 1 when a = 4", "11", ["12", "9", "10"], "3 x 4 = 12, then 12 - 1 = 11."),
    ("the value of 15 - 2b when b = 4", "7", ["11", "5", "9"], "2 x 4 = 8, then 15 - 8 = 7."),
    ("the value of a in 5a + 10 = 25", "3", ["4", "5", "2"], "5a = 15, so a = 3."),
    ("the simplified form of a + a + a", "3a", ["a cubed", "a + 3", "9a"], "Three a's added make 3a."),
    ("the next term in the pattern 100, 90, 80, 70", "60", ["65", "50", "80"], "Each term subtracts 10."),
    ("the value of 2 cubed + x when x = 2", "10", ["8", "4", "12"], "2 cubed is 8, then 8 + 2 = 10."),
    ("the value of x in x - 8 = 5", "13", ["3", "10", "15"], "Add 8 to 5."),
    ("the value of x in 9x = 45", "5", ["6", "9", "4"], "45 / 9 = 5."),
    ("the value of x in 2x + 4 = 14", "5", ["4", "10", "7"], "2x = 10, so x = 5."),
]

ALG_TEMPLATES = [
    "What is {q}?",
    "Find {q}.",
    "Determine {q}.",
    "Evaluate {q}.",
    "Which option gives {q}?",
    "Select the correct value of {q}.",
    "Pick the right answer for {q}.",
]

# ---------------------------------------------------------------------------
# Geometry & Mensuration  (40 seeds)
# ---------------------------------------------------------------------------
GEOM_SEEDS = [
    ("the sum of the interior angles of a triangle", "180 degrees", ["90 degrees", "360 degrees", "270 degrees"], "Interior angles of any triangle add to 180 degrees."),
    ("the sum of the interior angles of a quadrilateral", "360 degrees", ["180 degrees", "540 degrees", "270 degrees"], "A quadrilateral's interior angles add to 360 degrees."),
    ("the number of sides of a pentagon", "5", ["4", "6", "7"], "Pentagon comes from the Greek for five."),
    ("the number of sides of a hexagon", "6", ["5", "8", "7"], "Hexagon has six sides."),
    ("the name of an angle measuring 90 degrees", "a right angle", ["an acute angle", "an obtuse angle", "a straight angle"], "A right angle is 90 degrees."),
    ("the name of an angle measuring 180 degrees", "a straight angle", ["a right angle", "a full angle", "an acute angle"], "A straight angle measures 180 degrees."),
    ("the name of an angle measuring 360 degrees", "a full angle", ["a straight angle", "a reflex angle", "a right angle"], "A full turn is 360 degrees."),
    ("the type of angle measuring 45 degrees", "an acute angle", ["an obtuse angle", "a right angle", "a reflex angle"], "Angles under 90 degrees are acute."),
    ("the type of angle over 90 degrees but under 180 degrees", "an obtuse angle", ["an acute angle", "a right angle", "a straight angle"], "Obtuse angles sit between 90 and 180 degrees."),
    ("the circumference of a circle with radius 5", "10 pi", ["5 pi", "20 pi", "25 pi"], "Circumference = 2 pi r = 2 pi x 5 = 10 pi."),
    ("the area of a circle with radius 7 using pi = 22/7", "154", ["147", "161", "44"], "Area = pi r squared = 22/7 x 49 = 154."),
    ("the area of a rectangle 5 by 8", "40", ["13", "26", "30"], "Area = length x width = 5 x 8 = 40."),
    ("the perimeter of a square with side 6", "24", ["12", "36", "18"], "Perimeter = 4 sides = 4 x 6 = 24."),
    ("the perimeter of a rectangle 4 by 7", "22", ["11", "28", "32"], "2 x (4 + 7) = 2 x 11 = 22."),
    ("the volume of a cube with side 3", "27", ["9", "18", "36"], "Volume = side cubed = 3 x 3 x 3 = 27."),
    ("the volume of a box 2 by 3 by 4", "24", ["9", "12", "36"], "Volume = 2 x 3 x 4 = 24."),
    ("the area of a triangle with base 10 and height 6", "30", ["60", "16", "35"], "Area = half x base x height = 0.5 x 10 x 6 = 30."),
    ("the number of vertices of a cube", "8", ["6", "12", "4"], "A cube has eight corners."),
    ("the number of faces of a cube", "6", ["4", "8", "12"], "A cube has six square faces."),
    ("the number of edges of a cube", "12", ["6", "8", "10"], "A cube has twelve edges."),
    ("the number of faces of a triangular pyramid", "4", ["3", "5", "6"], "Four triangular faces: one base and three sides."),
    ("the number of faces of a cylinder", "3", ["2", "4", "5"], "Two circular ends and one curved surface."),
    ("a quarter of a full turn in degrees", "90 degrees", ["45 degrees", "135 degrees", "180 degrees"], "360 divided by 4 is 90."),
    ("30 degrees expressed in radians", "pi over 6", ["pi over 3", "pi over 4", "pi over 12"], "30 is one twelfth of 360, and pi is half a turn, so pi/6."),
    ("the angle supplementary to 40 degrees", "140 degrees", ["50 degrees", "100 degrees", "150 degrees"], "Supplementary angles add to 180, so 180 - 40 = 140."),
    ("the angle complementary to 35 degrees", "55 degrees", ["45 degrees", "65 degrees", "145 degrees"], "Complementary angles add to 90, so 90 - 35 = 55."),
    ("the number of lines of symmetry of an equilateral triangle", "3", ["1", "2", "4"], "Each vertex to the midpoint of the opposite side."),
    ("the number of lines of symmetry of a square", "4", ["2", "3", "6"], "Two diagonals and two midlines."),
    ("the number of lines of symmetry of a rectangle", "2", ["1", "4", "0"], "One vertical and one horizontal midline."),
    ("the number of lines of symmetry of a circle", "infinite", ["1", "2", "4"], "Every line through the centre is a line of symmetry."),
    ("the relationship of opposite angles in a parallelogram", "they are equal", ["they add to 180 degrees", "they are right", "they are always acute"], "Opposite angles of a parallelogram are equal."),
    ("the relationship of opposite sides in a rhombus", "they are parallel", ["they are perpendicular", "they are curved", "they are unequal"], "A rhombus is a special parallelogram with parallel sides."),
    ("the property of the sides of a rhombus", "all four are equal in length", ["they differ in length", "they are curved", "only two are equal"], "All four sides of a rhombus are the same length."),
    ("the measure of each angle of an equilateral triangle", "60 degrees", ["90 degrees", "45 degrees", "75 degrees"], "180 divided equally by 3 is 60."),
    ("the measure of each angle of a square", "90 degrees", ["45 degrees", "60 degrees", "120 degrees"], "A square has four right angles."),
    ("the sum of the interior angles of a pentagon", "540 degrees", ["720 degrees", "360 degrees", "900 degrees"], "(5 - 2) x 180 = 540."),
    ("the sum of the interior angles of a hexagon", "720 degrees", ["540 degrees", "900 degrees", "360 degrees"], "(6 - 2) x 180 = 720."),
    ("the sum of the exterior angles of any polygon", "360 degrees", ["180 degrees", "90 degrees", "720 degrees"], "A full turn around the polygon is 360 degrees."),
    ("the number of sides of a polygon whose interior angles add to 540 degrees", "5", ["4", "6", "7"], "540 / 180 + 2 = 5 sides."),
    ("the area of a triangle with base 8 and height 5", "20", ["40", "13", "10"], "Area = half x base x height = 0.5 x 8 x 5 = 20."),
]

GEOM_TEMPLATES = [
    "What is {q}?",
    "Find {q}.",
    "Determine {q}.",
    "Calculate {q}.",
    "Which option gives {q}?",
    "Select the correct value of {q}.",
    "Pick the right answer for {q}.",
]

# ---------------------------------------------------------------------------
# Data Handling & Probability  (40 seeds)
# ---------------------------------------------------------------------------
DATA_SEEDS = [
    ("the mean of 2, 4, 6", "4", ["3", "5", "12"], "Add to 12, divide by 3."),
    ("the median of 3, 1, 7", "3", ["1", "7", "4"], "Order them: 1, 3, 7; the middle is 3."),
    ("the mode of 4, 4, 7, 9", "4", ["7", "9", "15"], "The most frequent value is 4."),
    ("the range of 5, 9, 2", "7", ["4", "5", "9"], "Largest minus smallest: 9 - 2 = 7."),
    ("the median of 1, 2, 3, 4, 5", "3", ["2", "4", "15"], "The middle value of five numbers is the third."),
    ("the mean of 10, 20, 30", "20", ["15", "25", "60"], "60 divided by 3 is 20."),
    ("the mode of 2, 3, 3, 5", "3", ["2", "5", "8"], "Three appears twice, the rest once."),
    ("the range of 1, 5, 9", "8", ["4", "6", "9"], "9 - 1 = 8."),
    ("the number of outcomes when one die is thrown", "6", ["4", "8", "12"], "A die has faces numbered 1 to 6."),
    ("the probability of heads on one coin toss", "1/2", ["1/4", "1", "2/3"], "Two equally likely outcomes, one is heads."),
    ("the probability of landing on a red face of a cube painted red on all sides", "1", ["0", "1/6", "1/2"], "Every outcome is red, so it is certain."),
    ("the probability of rolling a 6 on a die", "1/6", ["1/2", "1/3", "6"], "One favourable face out of six."),
    ("the angle of a pie chart sector representing 25 percent", "90 degrees", ["45 degrees", "135 degrees", "60 degrees"], "25% of 360 degrees is 90 degrees."),
    ("100 percent as a fraction", "1", ["0", "1/2", "10"], "A whole is the fraction 1."),
    ("50 percent of 30", "15", ["10", "30", "5"], "Half of 30 is 15."),
    ("10 percent of 80", "8", ["4", "16", "80"], "One tenth of 80 is 8."),
    ("the total of all probabilities in one experiment", "1", ["0", "100", "10"], "All outcomes together have probability 1."),
    ("the probability of an impossible event", "0", ["1", "1/2", "100"], "An event that cannot happen has probability 0."),
    ("the name of the most frequent value in a data set", "the mode", ["the median", "the mean", "the range"], "Frequency peaks define the mode."),
    ("the name of the middle value of ordered data", "the median", ["the mode", "the mean", "the range"], "Ordering and picking the centre gives the median."),
    ("the name of the average of a set of numbers", "the mean", ["the mode", "the median", "the range"], "Sum divided by count is the mean."),
    ("the name of the difference between the largest and smallest values", "the range", ["the mean", "the mode", "the median"], "Spread is measured by the range."),
    ("the tally mark for 5", "four vertical lines with a diagonal across", ["five vertical lines", "a single cross", "two vertical lines"], "The fifth stroke crosses the group of four."),
    ("the meaning of the height of a bar on a frequency bar chart", "the frequency", ["the label", "the total", "the mode"], "Bar height counts how often a value occurs."),
    ("the number of days in a week", "7", ["5", "6", "10"], "A week has seven days."),
    ("the number of months in a year", "12", ["10", "11", "14"], "A year has twelve months."),
    ("the number of days in a leap year", "366", ["365", "364", "367"], "Leap years have one extra day."),
    ("the number of days in a common year", "365", ["366", "364", "360"], "A common year has 365 days."),
    ("the number of hours in a day", "24", ["12", "48", "100"], "A day is 24 hours."),
    ("the number of minutes in an hour", "60", ["100", "30", "24"], "Sixty minutes make one hour."),
    ("the name of a chart that uses bars to show frequencies", "a bar chart", ["a line chart", "a pie chart", "a tally"], "Bars represent each frequency."),
    ("the chart type used to show change over time", "a line chart", ["a pie chart", "a bar chart", "a table"], "Joined points trace trends through time."),
    ("the purpose of a pie chart", "to show parts of a whole", ["to show growth over time", "to show averages", "to show ranges"], "Sectors compare shares of one total."),
    ("the number of outcomes when two coins are tossed", "4", ["2", "3", "8"], "Head or tail on each coin: 2 x 2 = 4."),
    ("the probability of an even number on a die", "1/2", ["1/6", "1/3", "2/6"], "Three even faces out of six, so half."),
    ("the probability of drawing a red ball from 3 red and 7 blue", "3/10", ["7/10", "3/7", "1/3"], "3 red out of 10 balls total."),
    ("the probability of a certain event", "1", ["0", "1/2", "100"], "Certain events always happen, probability 1."),
    ("the mean of 5, 5, 5", "5", ["15", "3", "1"], "Same numbers average to themselves."),
    ("the median of 2, 2, 4, 4, 6", "4", ["2", "3", "6"], "The middle of five ordered values is the third."),
    ("the median of 2, 2, 4, 4", "3", ["2", "4", "5"], "With four ordered values, average the two middle ones: (2 + 4) / 2 = 3."),
]

DATA_TEMPLATES = [
    "What is {q}?",
    "Find {q}.",
    "Determine {q}.",
    "Calculate {q}.",
    "Which option gives {q}?",
    "Select the correct value of {q}.",
    "Pick the right answer for {q}.",
]
