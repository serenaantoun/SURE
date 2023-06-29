cv2.drawContours(combined_img, contours, b_idx, colors[k], 2)
cnt_idx = np.squeeze(np.where(hier[0, :, 3] == b_idx))
    if cnt_idx.size > 0:
        inner_contours = [contours[c_idx] for c_idx in np.nditer(cnt_idx)]
        cv2.drawContours(combined_img, inner_contours, -1, colors[k], 2)

    k += 1

# Display the combined image
cv2.imshow("Combined Contours", combined_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
