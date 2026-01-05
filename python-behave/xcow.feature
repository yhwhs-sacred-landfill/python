Feature: xcow

  Scenario: run a fancy cow
     Given we have xcowsay installed
      When we call xcowsay
      Then it should display a graphical cow
