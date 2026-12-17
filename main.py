"""CLI Python penghitung biaya listrik rumah dari daya watt, jam pakai, dan tarif per kWh."""
import argparse
def biaya_listrik(watt,jam_per_hari,hari,tarif):
    kwh=watt/1000*jam_per_hari*hari; return kwh,kwh*tarif
def main():
    p=argparse.ArgumentParser(description="Biaya listrik"); p.add_argument("watt",type=float); p.add_argument("jam",type=float); p.add_argument("--hari",type=int,default=30); p.add_argument("--tarif",type=float,default=1444); a=p.parse_args()
    kwh,biaya=biaya_listrik(a.watt,a.jam,a.hari,a.tarif); print(f"Pemakaian: {kwh:.2f} kWh\nBiaya: Rp{biaya:,.0f}")
if __name__=="__main__": main()
