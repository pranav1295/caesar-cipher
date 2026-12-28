def caesar_cipher(text, shift, mode='encrypt'):
    """
    Encrypts or decrypts text using the Caesar Cipher algorithm.
    
    Parameters:
    text (str): The message to process
    shift (int): The shift value
    mode (str): 'encrypt' or 'decrypt'
    
    Returns:
    str: The processed text
    """
    if mode == 'decrypt':
        shift = -shift  # Reverse the shift for decryption
    
    result = []
    
    for char in text:
        if char.isupper():
            # Shift within uppercase A-Z range
            shifted = (ord(char) - ord('A') + shift) % 26
            result.append(chr(shifted + ord('A')))
        elif char.islower():
            # Shift within lowercase a-z range
            shifted = (ord(char) - ord('a') + shift) % 26
            result.append(chr(shifted + ord('a')))
        else:
            # Leave non-alphabet characters unchanged (spaces, numbers, punctuation)
            result.append(char)
    
    return ''.join(result)


def main():
    print("=== Caesar Cipher Program ===")
    print("1. Encrypt")
    print("2. Decrypt")
    
    choice = input("Choose an option (1 or 2): ").strip()
    message = input("Enter your message: ")
    
    try:
        shift = int(input("Enter the shift value (integer): "))
    except ValueError:
        print("Invalid shift value. Please enter an integer.")
        return
    
    if choice == '1':
        encrypted = caesar_cipher(message, shift, mode='encrypt')
        print(f"\nEncrypted message: {encrypted}")
    elif choice == '2':
        decrypted = caesar_cipher(message, shift, mode='decrypt')
        print(f"\nDecrypted message: {decrypted}")
    else:
        print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
    /* ===== SEO Panel (Editor Sidebar) ===== */
.admin-blog-shell .seo-slug-group {
	display: flex;
	align-items: stretch;
	border: 1px solid var(--gray-300);
	border-radius: var(--radius);
	background: #fff;
	overflow: hidden;
	transition: border-color 0.15s, box-shadow 0.15s;
}
.admin-blog-shell .seo-slug-group:focus-within {
	border-color: var(--primary-500);
	box-shadow: 0 0 0 3px var(--primary-50);
}
.admin-blog-shell .seo-slug-prefix {
	display: flex;
	align-items: center;
	padding: 0 10px 0 12px;
	background: var(--gray-50);
	border-right: 1px solid var(--gray-200);
	font-size: 12px;
	color: var(--gray-500);
	white-space: nowrap;
}
.admin-blog-shell .seo-slug-group input {
	flex: 1;
	min-width: 0;
	border: none;
	outline: none;
	padding: 10px 12px;
	font-size: 13px;
	color: var(--gray-900);
	font-family: inherit;
}

/* Character counter + progress bar */
.admin-blog-shell .seo-field-meta {
	display: flex;
	justify-content: space-between;
	align-items: center;
	margin-top: 6px;
	font-size: 11px;
	color: var(--gray-500);
}
.admin-blog-shell .seo-counter.good {
	color: var(--success-700);
	font-weight: 600;
}
.admin-blog-shell .seo-counter.warn {
	color: var(--warning-600);
	font-weight: 600;
}
.admin-blog-shell .seo-counter.bad {
	color: var(--danger-600);
	font-weight: 600;
}
.admin-blog-shell .seo-bar {
	height: 4px;
	width: 100%;
	background: var(--gray-100);
	border-radius: 999px;
	overflow: hidden;
	margin-top: 4px;
}
.admin-blog-shell .seo-bar-fill {
	height: 100%;
	border-radius: 999px;
	transition: width 0.2s ease, background-color 0.2s ease;
	background: var(--gray-300);
}
.admin-blog-shell .seo-bar-fill.good { background: var(--success-500); }
.admin-blog-shell .seo-bar-fill.warn { background: var(--warning-500); }
.admin-blog-shell .seo-bar-fill.bad  { background: var(--danger-500); }

/* Live Google SERP Preview */
.admin-blog-shell .serp-preview {
	background: #fff;
	border: 1px solid var(--gray-200);
	border-radius: var(--radius-md);
	padding: 14px 16px;
	margin-bottom: 16px;
}
.admin-blog-shell .serp-preview-label {
	font-size: 10px;
	font-weight: 600;
	text-transform: uppercase;
	letter-spacing: 0.6px;
	color: var(--gray-400);
	margin-bottom: 8px;
}
.admin-blog-shell .serp-preview-url {
	font-size: 12px;
	color: #202124;
	margin-bottom: 3px;
	white-space: nowrap;
	overflow: hidden;
	text-overflow: ellipsis;
}
.admin-blog-shell .serp-preview-title {
	font-size: 16px;
	line-height: 1.3;
	font-weight: 500;
	color: #1a0dab;
	margin-bottom: 4px;
	display: -webkit-box;
	-webkit-line-clamp: 2;
	line-clamp: 2;
	-webkit-box-orient: vertical;
	overflow: hidden;
}
.admin-blog-shell .serp-preview-desc {
	font-size: 13px;
	line-height: 1.45;
	color: #4d5156;
	display: -webkit-box;
	-webkit-line-clamp: 2;
	line-clamp: 2;
	-webkit-box-orient: vertical;
	overflow: hidden;
}

/* SEO Checklist */
.admin-blog-shell .seo-checklist {
	display: flex;
	flex-direction: column;
	gap: 8px;
	margin-top: 12px;
}
.admin-blog-shell .seo-check-item {
	display: flex;
	align-items: center;
	gap: 8px;
	font-size: 12px;
	color: var(--gray-600);
}
.admin-blog-shell .seo-check-dot {
	width: 8px;
	height: 8px;
	border-radius: 50%;
	flex-shrink: 0;
	background: var(--gray-300);
}
.admin-blog-shell .seo-check-item.pass .seo-check-dot { background: var(--success-500); }
.admin-blog-shell .seo-check-item.warn .seo-check-dot { background: var(--warning-500); }
.admin-blog-shell .seo-check-item.fail .seo-check-dot { background: var(--danger-500); }

/* Image size warning inside .editor-sidebar */
.admin-blog-shell .seo-image-warning {
	margin-top: 8px;
	padding: 8px 10px;
	border-radius: var(--radius-sm);
	background: var(--warning-50);
	border: 1px solid var(--warning-100);
	color: var(--warning-600);
	font-size: 12px;
	line-height: 1.4;
}

/* SEO Score Pill for .blog-table & cards */
.admin-blog-shell .seo-score-badge {
	display: inline-flex;
	align-items: center;
	gap: 5px;
	padding: 4px 10px;
	border-radius: 999px;
	font-size: 11px;
	font-weight: 600;
}
.admin-blog-shell .seo-score-badge.good {
	background: var(--success-50);
	color: var(--success-700);
}
.admin-blog-shell .seo-score-badge.warn {
	background: var(--warning-50);
	color: var(--warning-600);
}
.admin-blog-shell .seo-score-badge.bad {
	background: var(--danger-50);
	color: var(--danger-600);
}
