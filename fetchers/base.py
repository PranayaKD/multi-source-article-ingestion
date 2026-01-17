from abc import ABC, abstractmethod
from typing import List, Dict


class BaseFetcher(ABC):
    source_name: str

    @abstractmethod
    def fetch(self) -> List[Dict]:
        pass
