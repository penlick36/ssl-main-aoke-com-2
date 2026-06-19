from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    keyword: str
    content: str
    url: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().isoformat(timespec="seconds")

    def formatted_output(self, header: str = "★ 关键词笔记") -> str:
        lines = [
            f"╔{'═' * 40}╗",
            f"║ {header:<38} ║",
            f"╠{'═' * 40}╣",
            f"║ 关键词 : {self.keyword:<28} ║",
            f"║ 内容   : {self.content:<28} ║",
        ]
        if self.url:
            lines.append(f"║ 来源   : {self.url:<28} ║")
        if self.tags:
            tags_str = ", ".join(self.tags)
            lines.append(f"║ 标签   : {tags_str:<28} ║")
        lines.append(f"║ 创建时间: {self.created_at:<19} ║")
        lines.append(f"╚{'═' * 40}╝")
        return "\n".join(lines)

    def to_dict(self) -> dict:
        return {
            "keyword": self.keyword,
            "content": self.content,
            "url": self.url,
            "tags": self.tags,
            "created_at": self.created_at,
        }

    @staticmethod
    def from_dict(data: dict) -> "KeywordNote":
        return KeywordNote(
            keyword=data["keyword"],
            content=data["content"],
            url=data.get("url", ""),
            tags=data.get("tags", []),
            created_at=data.get("created_at"),
        )


def display_notes(notes: List[KeywordNote], title: str = "📚 笔记汇总") -> None:
    print(f"\n{'=' * 44}")
    print(f"  {title}")
    print(f"{'=' * 44}")
    for idx, note in enumerate(notes, start=1):
        print(f"\n  笔记 #{idx}")
        print(note.formatted_output())
        print()


def generate_sample_data() -> List[KeywordNote]:
    return [
        KeywordNote(
            keyword="aoke",
            content="该关键词用于内部标记与分类，关联平台数据整合。",
            url="https://ssl-main-aoke.com",
            tags=["标记", "分类", "平台"],
        ),
        KeywordNote(
            keyword="aoke-utils",
            content="为 aoke 生态提供辅助工具，包括日志、配置等模块。",
            tags=["aoke", "工具", "配置"],
        ),
        KeywordNote(
            keyword="aoke-config",
            content="默认配置模板，用于快速初始化 aoke 项目。",
            url="https://ssl-main-aoke.com/config",
            tags=["模板", "初始化"],
        ),
    ]


def filter_by_keyword(notes: List[KeywordNote], keyword: str) -> List[KeywordNote]:
    return [note for note in notes if keyword.lower() in note.keyword.lower()]


def main() -> None:
    notes = generate_sample_data()

    print("所有笔记：")
    display_notes(notes)

    print("筛选包含 'aoke' 的笔记：")
    filtered = filter_by_keyword(notes, "aoke")
    display_notes(filtered, title="🔍 筛选结果（aoke）")


if __name__ == "__main__":
    main()