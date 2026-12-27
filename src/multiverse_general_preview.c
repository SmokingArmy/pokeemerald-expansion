/* Runtime test timing profile. Durations use 1 << source speed field; original engine phase/loop behavior is not yet verified. All seven frame tables are enabled on the isolated tileset pair. */
#include <stdint.h>
typedef void (*MGEmit)(const uint16_t *, unsigned, unsigned);
int MGQueueFrames(const int selected[7], unsigned freeTransfers, MGEmit emit);
static const unsigned mgCount[7] = {22,11,3,7,63,5,5};
static const unsigned mgPeriod[7] = {8,16,32,8,16,32,32};
static const unsigned mgInitial[7] = {16,0,0,6,0,0,0};
static unsigned mgFrame[7], mgElapsed[7];
void MGResetPreview(void) {
    unsigned i;
    for(i=0;i<7;i++){mgFrame[i]=mgInitial[i];mgElapsed[i]=0;}
}
int MGTickPreview(unsigned freeTransfers, MGEmit emit) {
    unsigned i; int selected[7]; int result;
    for(i=0;i<7;i++){
        selected[i]=-1;
        if(mgPeriod[i]){
            if(mgElapsed[i]<mgPeriod[i]) ++mgElapsed[i];
            if(mgElapsed[i]==mgPeriod[i]) selected[i]=(int)((mgFrame[i]+1)%mgCount[i]);
        }
    }
    result=MGQueueFrames(selected,freeTransfers,emit);
    if(result>=0) for(i=0;i<7;i++) if(selected[i]>=0){mgFrame[i]=(unsigned)selected[i];mgElapsed[i]=0;}
    return result;
}
