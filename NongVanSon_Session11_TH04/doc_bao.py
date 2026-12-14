"""Nghiep vu nut Quay lai, Tien toi tren ung dung doc bao VnExpress.

current la bai dang doc. back giu cac bai co the quay lai (gan nhat o cuoi),
la deque(maxlen=MAX_BACK). forward la list dung nhu ngan xep.
"""
from collections import deque

MAX_BACK = 5


class Reader:
    """Co san. Trang thai nguoi doc: bat dau o trang chu "A100"."""

    def __init__(self):
        self.current = "A100"
        self.back = deque(maxlen=MAX_BACK)
        self.forward = []


def check_code(text):
    """Co san. Ma bai viet hoa, bo khoang trang; dang "A" + 3 chu so, sai bao ValueError("Ma bai phai co dang A va 3 chu so")."""
    code = text.strip().upper()
    if len(code) != 4 or code[0] != "A" or not code[1:].isdigit():
        raise ValueError("Mã bài phải có dạng A và 3 chữ số")
    return code


def visit(reader, text):
    """Mo bai moi, khong mo lai bai dang doc."""
    code = check_code(text)

    if code == reader.current:
        raise ValueError(f"Bạn đang đọc bài {reader.current}")

    # Luu bai hien tai; deque tu loai bai cu nhat neu da du 5 bai.
    reader.back.append(reader.current)
    reader.current = code

    # Mo bai moi tao nhanh lich su moi, khong con tien toi duoc.
    reader.forward.clear()
    return reader.current


def go_back(reader):
    """Quay lai bai gan nhat; neu khong co thi bao ValueError."""
    if not reader.back:
        raise ValueError("Không có bài để quay lại")

    # Bai dang doc se tro thanh bai co the tien toi.
    reader.forward.append(reader.current)
    reader.current = reader.back.pop()
    return reader.current


def go_forward(reader):
    """Tien toi bai vua roi di; neu khong co thi bao ValueError."""
    if not reader.forward:
        raise ValueError("Không có bài để tiến tới")

    # Bai dang doc duoc dua vao lich su quay lai.
    reader.back.append(reader.current)
    reader.current = reader.forward.pop()
    return reader.current


def history(reader, which):
    """Tra ve thu tu cac bai se duoc mo khi bam nut tuong ung."""
    if which == "back":
        return list(reversed(reader.back))
    if which == "forward":
        return list(reversed(reader.forward))
    raise ValueError("Loại lịch sử không hợp lệ")
