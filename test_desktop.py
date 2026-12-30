import unittest
from unittest.mock import MagicMock
from main import App, train, forecast, events

class DesktopTest(unittest.TestCase):
    def test_frames(self):
        model,_=train()
        for q in (6,8,12,16,18,24):
            app=MagicMock()
            app.canvas.winfo_width.return_value=600
            app.plan,_,price,time=forecast(model,q,100,'Lowest cost')
            self.assertAlmostEqual(price,100*app.plan['cost'])
            app.frames=list(events(app.plan))
            self.assertEqual(app.frames[-1][1],q)
            for tick in range(len(app.frames)*30):
                App.draw(app,tick)
                app.reset_mock()
        with self.assertRaises(ValueError):
            forecast(model,18,0,'Shortest cycle')
