"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""
from parcel import Parcel

# Write the entire ParcelDesk class below.
class ParcelDesk:
    def __init__(self):
        self._storage = []
        self._receipt_amount = 0
        self._receipt = []

    @property
    def storage(self):
        return self._storage

    @property
    def receipt_amount(self):
        return self._receipt_amount

    @property
    def receipt(self):
        return self._receipt

    def register(self, id, owner) -> Parcel:
        p = Parcel(id, owner)
        self._storage.append(p)

    def find(self, id) -> Parcel:           
        for parcel in self.storage:
            if id == parcel.tracking_id:
                return parcel
        raise KeyError("missing tracking ID")

    def pending_for(self, owner):
        pending_parcel = []
        for p in self.storage:
            if p.owner == owner:
                pending_parcel.append(p.tracking_id)
        return sorted(pending_parcel)

    def pickup(self, id, owner) -> str:
        parcel = self.find(id)
        if parcel.owner != owner:
            raise ValueError
        if parcel.collected == True:
            raise ValueError("already collected")
        parcel.mark_collected()
        self._receipt_amount += 1
        receipt_num = self.receipt_amount
        receipt = f"Receipt #{receipt_num}: {parcel.tracking_id} ({parcel.owner})"
        self._receipt.append(receipt)
        return receipt

    def history(self):
        return sorted(self.receipt)

    def __len__(self, desk):
        pending = []
        for parcel in desk.storage:
            if parcel.collected == False:
                pending.append(parcel)
        return len(parcel)