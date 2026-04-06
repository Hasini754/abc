# EMI Master - Stage 1
print("--- EMI MASTER: Loan Input System ---")

# Capturing User Inputs
principal = float(input("Enter Loan Amount (Principal): "))
annual_rate = float(input("Enter Annual Interest Rate (in %): "))
tenure_years = int(input("Enter Loan Tenure (in years): "))

# Basic Validation
if principal > 0 and annual_rate > 0 and tenure_years > 0:
    print("\n--- Loan Details Captured ---")
    print(f"Principal Amount: {principal}")
    print(f"Annual Interest Rate: {annual_rate}%")
    print(f"Tenure: {tenure_years} years ({tenure_years * 12} months)")
else:
    print("Error: Please enter positive values for all ffields.")
