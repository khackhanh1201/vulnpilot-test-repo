# vulnpilot-test-repo

> ⚠️ **Repo cố tình chứa dependency có lỗ hổng đã công bố (CVE).**
> Mục đích duy nhất: làm dữ liệu kiểm thử cho công cụ quét lỗ hổng thư viện (VulnPilot – VSOC-15, Dependabot, pip-audit, OSV-Scanner, Trivy…).
> Không có mã khai thác. **Không deploy, không cài các gói này vào môi trường thật.**

## Cấu trúc

| File | Vai trò |
|---|---|
| `requirements.txt` | Danh sách thư viện Python bị ghim ở phiên bản cũ có CVE |
| `app.py` | Ứng dụng Flask tối giản (chỉ để repo trông như một dự án thật) |
| `.github/dependabot.yml` | Bật Dependabot quét `pip` để đối chiếu kết quả với VulnPilot |

## Kết quả mong đợi (ground truth tham khảo)

Danh sách dưới đây là **một số** CVE tiêu biểu, không phải toàn bộ. Mỗi phiên bản cũ thường dính nhiều CVE hơn; hãy dùng `pip-audit` hoặc OSV để lấy danh sách đầy đủ.

| Thư viện | Phiên bản | CVE tiêu biểu | Mô tả ngắn | Bản vá |
|---|---|---|---|---|
| PyYAML | 5.3 | CVE-2020-1747 | Thực thi mã tùy ý khi dùng `full_load` / `FullLoader` với YAML không tin cậy (CVSS 9.8) | 5.3.1 |
| Pillow | 6.2.0 | CVE-2020-5312 | Tràn bộ đệm khi giải mã ảnh PCX (CVSS 9.8) | 6.2.2 |
| Django | 2.2.0 | CVE-2019-14234 | SQL injection qua key transform của JSONField/HStoreField | 2.2.4 |
| Django | 2.2.0 | CVE-2019-19844 | Chiếm tài khoản qua form đặt lại mật khẩu | 2.2.9 |
| Django | 2.2.0 | CVE-2019-12308 | XSS trong `AdminURLFieldWidget` | 2.2.2 |
| requests | 2.19.1 | CVE-2018-18074 | Lộ header `Authorization` khi redirect từ https sang http | 2.20.0 |
| urllib3 | 1.22 | CVE-2018-20060 | Giữ header `Authorization` khi redirect sang host khác | 1.23 |
| urllib3 | 1.22 | CVE-2019-11324 | Xác thực chứng chỉ sai khi dùng CA tùy chỉnh | 1.24.2 |
| Jinja2 | 2.10 | CVE-2019-10906 | Thoát sandbox qua `str.format_map` | 2.10.1 |
| Werkzeug | 0.15.2 | CVE-2019-14806 | PIN debugger kém ngẫu nhiên khi chạy trong Docker | 0.15.3 |

Gợi ý kịch bản test xếp hạng rủi ro: PyYAML và Pillow có CVSS 9.8 nhưng mức rủi ro thực tế còn phụ thuộc vào việc code có thật sự gọi tới hàm lỗi hay không. Trong `app.py`, YAML được đọc bằng `safe_load` và không xử lý ảnh PCX, nên một công cụ ưu tiên theo ngữ cảnh có thể hạ mức ưu tiên của hai lỗi này.

## Tự kiểm tra

```bash
pip install pip-audit
pip-audit -r requirements.txt --no-deps
```
