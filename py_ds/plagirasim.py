from copydetect import CodeFingerprint, compare_files

# 1. Create 'fingerprints' of your code files
# The numbers (25, 1) are sensitivity settings
fp1 = CodeFingerprint("student_a.dart", 25, 1)
fp2 = CodeFingerprint("student_b.dart", 25, 1)

# 2. Compare them
token_overlap, similarities, slices = compare_files(fp1, fp2)

print(f"Similarity Score: {similarities[0] * 100:.2f}%")
print(f"Token Overlap: {token_overlap} tokens")