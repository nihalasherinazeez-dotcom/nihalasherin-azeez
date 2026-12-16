"""Approximate, state-based version of IMD's four homogeneous rainfall regions.
Check the assignment against IMD's subdivision map before publication."""
REGION_OF_STATE = {
 # Northwest India
 "Jammu & Kashmir":"NW","Ladakh":"NW","Himachal Pradesh":"NW","Uttarakhand":"NW","Punjab":"NW",
 "Haryana":"NW","Chandigarh":"NW","Delhi":"NW","Uttar Pradesh":"NW","Rajasthan":"NW",
 # Central India
 "Gujarat":"CI","Dadra and Nagar Haveli and Daman and Diu":"CI","Goa":"CI","Maharashtra":"CI",
 "Madhya Pradesh":"CI","Chhattisgarh":"CI","Odisha":"CI",
 # South Peninsula
 "Andhra Pradesh":"SP","Telangana":"SP","Karnataka":"SP","Kerala":"SP","Tamil Nadu":"SP",
 "Puducherry":"SP","Lakshadweep":"SP","Andaman & Nicobar":"SP",
 # East and Northeast India
 "Bihar":"NE","Jharkhand":"NE","West Bengal":"NE","Sikkim":"NE","Assam":"NE","Meghalaya":"NE",
 "Arunachal Pradesh":"NE","Nagaland":"NE","Manipur":"NE","Mizoram":"NE","Tripura":"NE",
}
