from dataclasses import dataclass

@dataclass
class HubRollout:
    hub: str
    staff_total: int
    staff_trained: int
    active_users: int
    support_tickets: int
    checklist_done: int
    checklist_total: int

    @property
    def training_rate(self):
        return round(self.staff_trained/self.staff_total,3)
    @property
    def adoption_rate(self):
        return round(self.active_users/self.staff_total,3)
    @property
    def readiness(self):
        score=0.4*self.training_rate+0.4*(self.checklist_done/self.checklist_total)+0.2*self.adoption_rate
        return round(score,3)
    @property
    def decision(self):
        return "go" if self.readiness>=0.8 and self.support_tickets<=10 else "support_first"

def rollout_report(hubs):
    return {h.hub:{"readiness":h.readiness,"training":h.training_rate,"adoption":h.adoption_rate,"decision":h.decision} for h in hubs}

def lowest_adoption(hubs):
    return min(hubs,key=lambda h:h.adoption_rate).hub

def sample_hubs():
    names=["Paris","London","New York","Hong Kong","Singapore","Milan"]
    return [HubRollout(name,40,38-i*2,34-i*3,4+i,9,10) for i,name in enumerate(names)]

def main():
    hubs=sample_hubs()
    for hub,row in rollout_report(hubs).items():
        print(hub,row)
    print("Needs most adoption support:",lowest_adoption(hubs))

if __name__=="__main__":
    main()
