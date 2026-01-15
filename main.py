def on_gesture_shake():
    CutebotPro.angle_running(CutebotProWheel.LEFT_WHEEL, 90, CutebotProAngleUnits.ANGLE)
    CutebotPro.distance_running(CutebotProOrientation.ADVANCE,
        50,
        CutebotProDistanceUnits.CM)
    CutebotPro.angle_running(CutebotProWheel.LEFT_WHEEL, 90, CutebotProAngleUnits.ANGLE)
    CutebotPro.distance_running(CutebotProOrientation.ADVANCE,
        50,
        CutebotProDistanceUnits.CM)
    CutebotPro.angle_running(CutebotProWheel.LEFT_WHEEL, 90, CutebotProAngleUnits.ANGLE)
    CutebotPro.distance_running(CutebotProOrientation.ADVANCE,
        50,
        CutebotProDistanceUnits.CM)
    CutebotPro.angle_running(CutebotProWheel.LEFT_WHEEL, 90, CutebotProAngleUnits.ANGLE)
    CutebotPro.distance_running(CutebotProOrientation.ADVANCE,
        50,
        CutebotProDistanceUnits.CM)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
