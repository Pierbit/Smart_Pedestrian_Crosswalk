import unittest

import smart_crosswalk
from mock import GPIO
from smart_crosswalk import SmartCrosswalk
from smart_crosswalk_error import SmartCrosswalkError
from unittest.mock import patch, MagicMock, call
from mock import GPIO


class TestSmartCrosswalk(unittest.TestCase):

    def setUp(self):
        self.crosswalk = SmartCrosswalk()

    #User story 1 acceptance
    def test_set_beacon_on(self):
        self.crosswalk.set_beacon(True)
        assert self.crosswalk.beacon_on == True

    @patch.object(GPIO, 'output')
    def test_set_beacon_called_output(self, mock_output: MagicMock):
        self.crosswalk.set_beacon(True)
        mock_output.assert_called_once()

    def test_set_beacon_raises_error(self):
        self.assertRaises(SmartCrosswalkError, self.crosswalk.set_beacon, 2)

    #User story 2 acceptance
    @patch.object(GPIO, 'input')
    def test_check_pedestrian_presence(self, mock_input: MagicMock):
        mock_input.return_value = GPIO.HIGH
        self.assertEqual(self.crosswalk.check_pedestrian_presence(), True)

    #User story 3 acceptance
    @patch.object(GPIO, 'input')
    def test_is_button_pressed(self, mock_input: MagicMock):
        mock_input.return_value = GPIO.LOW
        self.assertEqual(self.crosswalk.is_button_pressed(), True)

    @patch.object(smart_crosswalk.time, 'sleep')
    @patch.object(GPIO, 'input')
    def test_activate_manual_beacon(self, mock_input: MagicMock, mock_sleep: MagicMock):
        mock_input.return_value = GPIO.LOW
        states = []
        mock_sleep.side_effect = lambda seconds: states.append(self.crosswalk.beacon_on)
        self.crosswalk.activate_manual_beacon()

        mock_sleep.assert_called_once_with(10.0)
        self.assertEqual(states, [True])
        self.assertFalse(self.crosswalk.beacon_on)

    #User story 4 acceptance
    @patch.object(smart_crosswalk.SmartCrosswalk, 'check_pedestrian_presence')
    @patch.object(smart_crosswalk.SmartCrosswalk, 'activate_manual_beacon')
    def test_manage_crosswalk(self, mock_check_pedestrian_presence: MagicMock,
                              mock_activate_manual_beacon: MagicMock):

        mock_check_pedestrian_presence.return_value = GPIO.HIGH
        self.crosswalk.manage_crosswalk()

        mock_activate_manual_beacon.assert_called_once()
        mock_check_pedestrian_presence.assert_called_once()

        self.assertEqual(self.crosswalk.beacon_on, True)



if __name__ == "__main__":
    unittest.main()